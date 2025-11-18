from sqlalchemy.orm import Session
from app import crud, schemas
from app.models.notification import NotificationType
from slack_sdk import WebClient
from slack_sdk.errors import SlackApiError
import boto3
from app.core.config import settings
from typing import Dict

class NotificationService:
    def __init__(self, db: Session):
        self.db = db
        self.slack_client = WebClient(token=settings.SLACK_BOT_TOKEN) if settings.SLACK_BOT_TOKEN else None
    
    def send_notification(
        self,
        title: str,
        message: str,
        notification_type: NotificationType,
        recipients: list | None = None
    ) -> Dict:
        """
        Send notification through specified channels.
        """
        results = {
            "sent": True,
            "recipients": 0
        }
        
        if notification_type == NotificationType.SLACK:
            results["recipients"] = self._send_slack_notification(title, message)
        elif notification_type == NotificationType.EMAIL:
            results["recipients"] = self._send_email_notification(title, message, recipients or [])
        else:
            # System notification
            pass
        
        return results
    
    def _send_slack_notification(self, title: str, message: str) -> int:
        """
        Send notification to Slack.
        """
        if not self.slack_client:
            return 0
        
        try:
            response = self.slack_client.chat_postMessage(
                channel=settings.SLACK_CHANNEL,
                text=f"*{title}*\n{message}"
            )
            return 1 if response["ok"] else 0
        except SlackApiError:
            return 0
    
    def _send_email_notification(self, title: str, message: str, recipients: list) -> int:
        """
        Send email notification.
        """
        if not recipients:
            return 0
        
        # Use AWS SES or SMTP server
        ses_client = boto3.client('ses', region_name='us-east-1')
        
        try:
            response = ses_client.send_email(
                Source=settings.EMAIL_SENDER,
                Destination={'ToAddresses': recipients},
                Message={
                    'Subject': {'Data': title},
                    'Body': {'Text': {'Data': message}}
                }
            )
            return len(recipients)
        except Exception:
            return 0