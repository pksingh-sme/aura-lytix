# API Specification

## Authentication

All API endpoints (except `/auth/login` and `/auth/register`) require a valid JWT token in the Authorization header:

```
Authorization: Bearer <token>
```

### POST /auth/register

Register a new user

**Request:**
```json
{
  "email": "user@example.com",
  "password": "secure_password",
  "full_name": "John Doe"
}
```

**Response:**
```json
{
  "id": 1,
  "email": "user@example.com",
  "full_name": "John Doe",
  "created_at": "2023-01-01T00:00:00Z"
}
```

### POST /auth/login

Authenticate a user and receive a JWT token

**Request:**
```json
{
  "email": "user@example.com",
  "password": "secure_password"
}
```

**Response:**
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

## File Management

### POST /files/upload

Upload a new file for processing

**Request (multipart/form-data):**
```
file: <binary_file>
metadata: {"tags": ["document", "important"]}
```

**Response:**
```json
{
  "id": "uuid-string",
  "filename": "document.pdf",
  "status": "uploaded",
  "size": 1024000,
  "content_type": "application/pdf",
  "created_at": "2023-01-01T00:00:00Z"
}
```

### GET /files

List all files with pagination

**Query Parameters:**
- `page`: Page number (default: 1)
- `size`: Items per page (default: 20)
- `status`: Filter by processing status

**Response:**
```json
{
  "items": [
    {
      "id": "uuid-string",
      "filename": "document.pdf",
      "status": "processed",
      "size": 1024000,
      "content_type": "application/pdf",
      "created_at": "2023-01-01T00:00:00Z",
      "processed_at": "2023-01-01T00:05:00Z"
    }
  ],
  "total": 1,
  "page": 1,
  "size": 20
}
```

### GET /files/{file_id}

Get file details

**Response:**
```json
{
  "id": "uuid-string",
  "filename": "document.pdf",
  "status": "processed",
  "size": 1024000,
  "content_type": "application/pdf",
  "created_at": "2023-01-01T00:00:00Z",
  "processed_at": "2023-01-01T00:05:00Z",
  "metadata": {
    "pages": 10,
    "words": 5000,
    "language": "en"
  },
  "transcript_id": "transcript-uuid",
  "embedding_ids": ["emb-1", "emb-2"]
}
```

### DELETE /files/{file_id}

Delete a file and all associated data

**Response:**
```json
{
  "message": "File deleted successfully"
}
```

## Processing Jobs

### GET /jobs

List all processing jobs

**Query Parameters:**
- `page`: Page number (default: 1)
- `size`: Items per page (default: 20)
- `status`: Filter by job status (pending, processing, completed, failed)

**Response:**
```json
{
  "items": [
    {
      "id": "job-uuid",
      "file_id": "file-uuid",
      "status": "completed",
      "task_type": "ocr",
      "created_at": "2023-01-01T00:00:00Z",
      "started_at": "2023-01-01T00:01:00Z",
      "completed_at": "2023-01-01T00:05:00Z"
    }
  ],
  "total": 1,
  "page": 1,
  "size": 20
}
```

### GET /jobs/{job_id}

Get job details

**Response:**
```json
{
  "id": "job-uuid",
  "file_id": "file-uuid",
  "status": "completed",
  "task_type": "ocr",
  "created_at": "2023-01-01T00:00:00Z",
  "started_at": "2023-01-01T00:01:00Z",
  "completed_at": "2023-01-01T00:05:00Z",
  "result": {
    "text": "Extracted text content...",
    "confidence": 0.95
  }
}
```

## Search

### POST /search

Perform semantic search across processed content

**Request:**
```json
{
  "query": "Find information about machine learning",
  "limit": 10,
  "filters": {
    "file_types": ["pdf", "docx"],
    "date_range": {
      "from": "2023-01-01",
      "to": "2023-12-31"
    }
  }
}
```

**Response:**
```json
{
  "results": [
    {
      "id": "result-uuid",
      "file_id": "file-uuid",
      "content": "Relevant text excerpt...",
      "score": 0.92,
      "metadata": {
        "page": 5,
        "timestamp": "00:02:30"
      }
    }
  ],
  "total": 1
}
```

## Chat

### POST /chat

Interact with the AI assistant using RAG

**Request:**
```json
{
  "message": "What is machine learning?",
  "context_files": ["file-uuid-1", "file-uuid-2"],
  "conversation_id": "conv-uuid"
}
```

**Response:**
```json
{
  "response": "Machine learning is a subset of artificial intelligence...",
  "sources": [
    {
      "file_id": "file-uuid-1",
      "excerpt": "According to the document, machine learning..."
    }
  ],
  "conversation_id": "conv-uuid"
}
```

### GET /chat/conversations

List chat conversations

**Response:**
```json
{
  "conversations": [
    {
      "id": "conv-uuid",
      "title": "Machine Learning Discussion",
      "created_at": "2023-01-01T00:00:00Z",
      "updated_at": "2023-01-01T01:00:00Z"
    }
  ]
}
```

### GET /chat/conversations/{conversation_id}

Get conversation history

**Response:**
```json
{
  "id": "conv-uuid",
  "title": "Machine Learning Discussion",
  "messages": [
    {
      "role": "user",
      "content": "What is machine learning?",
      "timestamp": "2023-01-01T00:00:00Z"
    },
    {
      "role": "assistant",
      "content": "Machine learning is a subset of artificial intelligence...",
      "sources": [...],
      "timestamp": "2023-01-01T00:00:30Z"
    }
  ]
}
```

## Admin

### GET /admin/metrics

Get system metrics for dashboard

**Response:**
```json
{
  "total_files": 1000,
  "processed_files": 950,
  "failed_files": 50,
  "pending_jobs": 10,
  "active_workers": 5,
  "storage_used": "50GB",
  "avg_processing_time": "120s"
}
```

### GET /admin/users

List all users (admin only)

**Response:**
```json
{
  "users": [
    {
      "id": 1,
      "email": "user@example.com",
      "full_name": "John Doe",
      "created_at": "2023-01-01T00:00:00Z",
      "last_login": "2023-01-01T00:00:00Z"
    }
  ]
}
```

### POST /admin/notifications

Send system notification

**Request:**
```json
{
  "title": "System Maintenance",
  "message": "Scheduled maintenance this weekend",
  "channels": ["email", "slack"]
}
```

**Response:**
```json
{
  "sent": true,
  "recipients": 100
}
```