from sqlalchemy.orm import Session
from app import crud
from app.models.file import File
from app.models.job import Job
from typing import Dict

class MetricsService:
    def __init__(self, db: Session):
        self.db = db
    
    def get_system_metrics(self) -> Dict:
        """
        Get system metrics for dashboard.
        """
        # Get total files
        total_files = self.db.query(File).count()
        
        # Get processed files
        processed_files = self.db.query(File).filter(File.status == "processed").count()
        
        # Get failed files
        failed_files = self.db.query(File).filter(File.status == "failed").count()
        
        # Get pending jobs
        pending_jobs = self.db.query(Job).filter(Job.status == "pending").count()
        
        # Get active workers (simplified implementation)
        active_workers = 5  # In a real implementation, this would query worker status
        
        # Get storage used (simplified implementation)
        storage_used = "50GB"  # In a real implementation, this would query storage usage
        
        # Get average processing time (simplified implementation)
        avg_processing_time = "120s"  # In a real implementation, this would calculate from job data
        
        return {
            "total_files": total_files,
            "processed_files": processed_files,
            "failed_files": failed_files,
            "pending_jobs": pending_jobs,
            "active_workers": active_workers,
            "storage_used": storage_used,
            "avg_processing_time": avg_processing_time
        }