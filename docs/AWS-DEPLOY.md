# AWS Deployment Guide

## Prerequisites

1. AWS Account with appropriate permissions
2. AWS CLI configured
3. Docker installed locally
4. ECR repositories created
5. Terraform (optional, for infrastructure as code)

## Push Docker Images to ECR

### Authenticate with ECR

```bash
aws ecr get-login-password --region us-west-2 | docker login --username AWS --password-stdin <account-id>.dkr.ecr.us-west-2.amazonaws.com
```

### Build and Push Images

```bash
# Backend
docker build -t multmodal-knowledge-studio/backend ./backend
docker tag multmodal-knowledge-studio/backend:latest <account-id>.dkr.ecr.us-west-2.amazonaws.com/multmodal-knowledge-studio/backend:latest
docker push <account-id>.dkr.ecr.us-west-2.amazonaws.com/multmodal-knowledge-studio/backend:latest

# Frontend
docker build -t multmodal-knowledge-studio/frontend ./frontend
docker tag multmodal-knowledge-studio/frontend:latest <account-id>.dkr.ecr.us-west-2.amazonaws.com/multmodal-knowledge-studio/frontend:latest
docker push <account-id>.dkr.ecr.us-west-2.amazonaws.com/multmodal-knowledge-studio/frontend:latest

# Worker
docker build -t multmodal-knowledge-studio/worker ./worker
docker tag multmodal-knowledge-studio/worker:latest <account-id>.dkr.ecr.us-west-2.amazonaws.com/multmodal-knowledge-studio/worker:latest
docker push <account-id>.dkr.ecr.us-west-2.amazonaws.com/multmodal-knowledge-studio/worker:latest
```

## Deploy on ECS Fargate

### Task Definitions

Create task definitions for each service:

```json
{
  "family": "multimodal-backend",
  "networkMode": "awsvpc",
  "requiresCompatibilities": ["FARGATE"],
  "cpu": "1024",
  "memory": "2048",
  "executionRoleArn": "arn:aws:iam::<account-id>:role/ecsTaskExecutionRole",
  "containerDefinitions": [
    {
      "name": "backend",
      "image": "<account-id>.dkr.ecr.us-west-2.amazonaws.com/multmodal-knowledge-studio/backend:latest",
      "portMappings": [
        {
          "containerPort": 8000,
          "protocol": "tcp"
        }
      ],
      "environment": [
        {
          "name": "DATABASE_URL",
          "value": "postgresql://user:password@rds-endpoint:5432/dbname"
        },
        {
          "name": "REDIS_URL",
          "value": "redis://redis-cluster-endpoint:6379"
        }
      ],
      "secrets": [
        {
          "name": "JWT_SECRET",
          "valueFrom": "arn:aws:ssm:us-west-2:<account-id>:parameter/jwt-secret"
        }
      ]
    }
  ]
}
```

### Services

Create ECS services for each component:

1. **Backend Service**
   - Load balanced with Application Load Balancer
   - Publicly accessible
   - Auto-scaling based on CPU utilization

2. **Worker Service**
   - Private subnet placement
   - Multiple instances for parallel processing
   - Auto-scaling based on queue depth

3. **Frontend Service**
   - Publicly accessible
   - Connected to backend through ALB
   - Static asset delivery optimization

## Setup RDS PostgreSQL

### Create Database Instance

```bash
aws rds create-db-instance \
    --db-instance-identifier multimodal-knowledge-studio-db \
    --db-instance-class db.t3.medium \
    --engine postgres \
    --master-username postgres \
    --master-user-password secure-password \
    --allocated-storage 100 \
    --backup-retention-period 7 \
    --multi-az \
    --storage-encrypted
```

### Run Migrations

Connect to the database and run Alembic migrations:

```bash
# From a bastion host or VPN connection
export DATABASE_URL=postgresql://postgres:secure-password@rds-endpoint:5432/multimodal
cd backend
alembic upgrade head
```

## S3 Buckets

### Create Buckets

```bash
# Main storage bucket
aws s3 mb s3://multimodal-knowledge-studio-storage

# Backup bucket
aws s3 mb s3://multimodal-knowledge-studio-backup

# Enable versioning
aws s3api put-bucket-versioning \
    --bucket multimodal-knowledge-studio-storage \
    --versioning-configuration Status=Enabled
```

### Configure CORS

```json
[
  {
    "AllowedHeaders": ["*"],
    "AllowedMethods": ["GET", "PUT", "POST", "DELETE"],
    "AllowedOrigins": ["*"],
    "ExposeHeaders": []
  }
]
```

## CloudWatch + Grafana Integration

### CloudWatch Alarms

Set up critical alarms:

```bash
# High CPU utilization
aws cloudwatch put-metric-alarm \
    --alarm-name backend-high-cpu \
    --alarm-description "Backend CPU utilization > 80%" \
    --metric-name CPUUtilization \
    --namespace AWS/ECS \
    --statistic Average \
    --period 300 \
    --threshold 80 \
    --comparison-operator GreaterThanThreshold \
    --dimensions Name=ClusterName,Value=multimodal-cluster \
    --evaluation-periods 2 \
    --alarm-actions arn:aws:sns:us-west-2:<account-id>:alerts-topic

# High latency
aws cloudwatch put-metric-alarm \
    --alarm-name api-high-latency \
    --alarm-description "API latency > 2 seconds" \
    --metric-name Latency \
    --namespace AWS/ApplicationELB \
    --statistic Average \
    --period 300 \
    --threshold 2 \
    --comparison-operator GreaterThanThreshold \
    --dimensions Name=LoadBalancer,Value=app/backend-lb/...
    --evaluation-periods 2 \
    --alarm-actions arn:aws:sns:us-west-2:<account-id>:alerts-topic
```

### Grafana Setup

1. Deploy Grafana on ECS or use Grafana Cloud
2. Configure CloudWatch data source
3. Import dashboards for:
   - ECS cluster metrics
   - RDS performance
   - Application logs
   - Business metrics

## Networking

### VPC Configuration

```yaml
VPC:
  CIDR: 10.0.0.0/16
  
Public Subnets:
  - 10.0.1.0/24 (us-west-2a)
  - 10.0.2.0/24 (us-west-2b)
  
Private Subnets:
  - 10.0.10.0/24 (us-west-2a)
  - 10.0.11.0/24 (us-west-2b)
  
Database Subnets:
  - 10.0.20.0/24 (us-west-2a)
  - 10.0.21.0/24 (us-west-2b)
```

### Security Groups

1. **Load Balancer SG**
   - Inbound: HTTP/HTTPS from internet
   - Outbound: HTTP to backend ECS services

2. **Backend SG**
   - Inbound: HTTP from Load Balancer SG
   - Outbound: PostgreSQL to RDS, Redis to ElastiCache

3. **Database SG**
   - Inbound: PostgreSQL from Backend SG
   - Outbound: None

## IAM Roles and Policies

### ECS Task Execution Role

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "ecr:GetAuthorizationToken",
        "ecr:BatchCheckLayerAvailability",
        "ecr:GetDownloadUrlForLayer",
        "ecr:BatchGetImage",
        "logs:CreateLogStream",
        "logs:PutLogEvents",
        "secretsmanager:GetSecretValue",
        "s3:GetObject",
        "s3:PutObject"
      ],
      "Resource": "*"
    }
  ]
}
```

### Worker Role

Additional permissions for worker nodes:
```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "s3:GetObject",
        "s3:PutObject",
        "s3:DeleteObject"
      ],
      "Resource": "arn:aws:s3:::multimodal-knowledge-studio-storage/*"
    }
  ]
}
```

## Disaster Recovery

### Backup Strategy

1. **Database Backups**
   - Automated daily snapshots
   - Point-in-time recovery enabled
   - Cross-region replication

2. **File Storage**
   - S3 versioning enabled
   - Cross-region replication to backup bucket
   - Lifecycle policies for cost optimization

3. **Application Configuration**
   - Parameter Store backups
   - ECS task definition versioning
   - Infrastructure as Code in version control

### Recovery Procedures

1. **Database Recovery**
   ```bash
   aws rds restore-db-instance-from-db-snapshot \
       --db-instance-identifier multimodal-recovery \
       --db-snapshot-identifier automated-snapshot
   ```

2. **Application Redeployment**
   - Update task definitions with restored database endpoint
   - Redeploy ECS services
   - Update DNS records

## Cost Optimization

### Resource Rightsizing

- Monitor CloudWatch metrics for CPU/memory usage
- Adjust ECS task sizes accordingly
- Use Spot instances for worker nodes where possible

### Storage Lifecycle

```json
{
  "Rules": [
    {
      "ID": "TransitionToIA",
      "Status": "Enabled",
      "Filter": {
        "Prefix": "processed/"
      },
      "Transitions": [
        {
          "Days": 30,
          "StorageClass": "STANDARD_IA"
        }
      ]
    }
  ]
}
```

### Auto Scaling

Configure auto scaling policies:
- Scale down during off-peak hours
- Scale up during processing peaks
- Use predictive scaling for scheduled loads

## Monitoring and Logging

### Centralized Logging

All services should send logs to CloudWatch Logs:
- Application logs
- Access logs
- Error logs
- Audit trails

### Log Groups Structure

```
/aws/ecs/multimodal/
├── backend/
├── frontend/
├── worker/
└── migration/
```

### Alerting Strategy

Implement a tiered alerting approach:
1. **Critical**: System downtime, data loss
2. **Warning**: Performance degradation, high error rates
3. **Info**: Processing completion, user activity