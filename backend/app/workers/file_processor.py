from celery import Task
from app.services import ocr_service, transcription_service, object_detection_service, embedding_service
from app import crud
from app.db.session import SessionLocal
from app.models.job import JobStatus
from app.utils.minio_client import MinioClient
import ffmpeg
import tempfile
import os

class ProcessFileTask(Task):
    name = "process_file"
    
    def run(self, file_id: str, job_type: str):
        """
        Process a file based on its type.
        """
        # Create database session
        db = SessionLocal()
        
        try:
            # Get file information
            file = crud.file.get(db, id=file_id)
            if not file:
                return {"status": "error", "message": "File not found"}
            
            # Update job status to processing
            job = crud.job.get_by_file(db, file_id=file_id)
            
            # Download file from MinIO
            minio_client = MinioClient()
            file_data = minio_client.download_file(file_id)
            
            # Process based on job type
            result = None
            if job_type == "ocr":
                result = self._process_ocr(file_id, file_data, db)
            elif job_type == "transcription":
                result = self._process_transcription(file_id, file_data, db)
            elif job_type == "object_detection":
                result = self._process_object_detection(file_id, file_data, db)
            
            # Update job status to completed
            if job:
                crud.job.update_status(db, db_obj=job, status=JobStatus.PROCESSING)
                crud.job.update_status(db, db_obj=job, status=JobStatus.COMPLETED, result=result)
            
            return {"status": "success", "result": result}
        
        except Exception as e:
            # Update job status to failed
            if job:
                crud.job.update_status(db, db_obj=job, status=JobStatus.FAILED, result={"error": str(e)})
            return {"status": "error", "message": str(e)}
        
        finally:
            db.close()
    
    def _process_ocr(self, file_id: str, file_data: bytes, db):
        """
        Process OCR for image or PDF files.
        """
        # Save file to temporary location
        with tempfile.NamedTemporaryFile(delete=False) as tmp_file:
            tmp_file.write(file_data)
            tmp_file_path = tmp_file.name
        
        try:
            # Process with OCR service
            ocr_result = ocr_service.process_file(tmp_file_path)
            
            # Generate embeddings
            embedding_svc = embedding_service.EmbeddingService()
            embeddings = embedding_svc.generate_embeddings_for_file(ocr_result["text"])
            
            # Save results to database
            # (Implementation would save OCR text and embeddings)
            
            return {"text": ocr_result["text"], "embeddings_count": len(embeddings)}
        
        finally:
            # Clean up temporary file
            os.unlink(tmp_file_path)
    
    def _process_transcription(self, file_id: str, file_data: bytes, db):
        """
        Process transcription for audio files.
        """
        # Save file to temporary location
        with tempfile.NamedTemporaryFile(delete=False) as tmp_file:
            tmp_file.write(file_data)
            tmp_file_path = tmp_file.name
        
        try:
            # Extract audio if video file
            audio_path = tmp_file_path
            if self._is_video_file(tmp_file_path):
                audio_path = self._extract_audio(tmp_file_path)
            
            # Process with transcription service
            transcription_result = transcription_service.transcribe_audio(audio_path)
            
            # Generate embeddings
            embedding_svc = embedding_service.EmbeddingService()
            embeddings = embedding_svc.generate_embeddings_for_file(transcription_result["text"])
            
            # Save results to database
            # (Implementation would save transcription and embeddings)
            
            return {"text": transcription_result["text"], "embeddings_count": len(embeddings)}
        
        finally:
            # Clean up temporary files
            os.unlink(tmp_file_path)
            if audio_path != tmp_file_path:
                os.unlink(audio_path)
    
    def _process_object_detection(self, file_id: str, file_data: bytes, db):
        """
        Process object detection for image or video files.
        """
        # Save file to temporary location
        with tempfile.NamedTemporaryFile(delete=False) as tmp_file:
            tmp_file.write(file_data)
            tmp_file_path = tmp_file.name
        
        try:
            # Extract frames if video file
            if self._is_video_file(tmp_file_path):
                frames = self._extract_frames(tmp_file_path)
            else:
                frames = [tmp_file_path]
            
            # Process with object detection service
            detections = []
            for frame_path in frames:
                frame_detections = object_detection_service.detect_objects(frame_path)
                detections.extend(frame_detections)
            
            # Generate embeddings for detected objects
            # (Implementation would generate embeddings for detected objects)
            
            return {"objects_detected": len(detections), "detections": detections}
        
        finally:
            # Clean up temporary files
            os.unlink(tmp_file_path)
            # Clean up extracted frames if any
    
    def _is_video_file(self, file_path: str) -> bool:
        """
        Check if file is a video file.
        """
        # Implementation would check file extension or metadata
        return file_path.endswith(('.mp4', '.avi', '.mov'))
    
    def _extract_audio(self, video_path: str) -> str:
        """
        Extract audio from video file.
        """
        audio_path = video_path + ".wav"
        ffmpeg.input(video_path).output(audio_path).run()
        return audio_path
    
    def _extract_frames(self, video_path: str) -> list:
        """
        Extract frames from video file.
        """
        # Implementation would extract key frames from video
        # For now, return empty list
        return []