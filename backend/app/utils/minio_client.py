from minio import Minio
from app.core.config import settings

class MinioClient:
    def __init__(self):
        self.client = Minio(
            settings.S3_ENDPOINT.replace("http://", "").replace("https://", ""),
            access_key=settings.S3_ACCESS_KEY,
            secret_key=settings.S3_SECRET_KEY,
            secure=settings.S3_ENDPOINT.startswith("https://")
        )
        
        # Make sure the bucket exists
        if not self.client.bucket_exists(settings.S3_BUCKET_NAME):
            self.client.make_bucket(settings.S3_BUCKET_NAME)
    
    def upload_file(self, file_id: str, file_data: bytes, content_type: str) -> str:
        """
        Upload a file to MinIO and return the URL.
        """
        self.client.put_object(
            settings.S3_BUCKET_NAME,
            file_id,
            file_data,
            len(file_data),
            content_type=content_type
        )
        return f"{settings.S3_ENDPOINT}/{settings.S3_BUCKET_NAME}/{file_id}"
    
    def download_file(self, file_id: str) -> bytes:
        """
        Download a file from MinIO.
        """
        response = self.client.get_object(settings.S3_BUCKET_NAME, file_id)
        return response.read()
    
    def delete_file(self, file_id: str) -> None:
        """
        Delete a file from MinIO.
        """
        self.client.remove_object(settings.S3_BUCKET_NAME, file_id)