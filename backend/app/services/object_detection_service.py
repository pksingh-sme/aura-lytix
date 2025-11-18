from ultralytics import YOLO
import cv2
from typing import List, Dict

def detect_objects(image_path: str) -> List[Dict]:
    """
    Detect objects in an image using YOLOv8.
    """
    # Load YOLO model
    model = YOLO('yolov8n.pt')
    
    # Perform object detection
    results = model(image_path)
    
    # Extract detections
    detections = []
    for result in results:
        for box in result.boxes:
            detection = {
                "class": result.names[int(box.cls)],
                "confidence": float(box.conf),
                "bbox": box.xyxy.tolist()[0]
            }
            detections.append(detection)
    
    return detections