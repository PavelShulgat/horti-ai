from fastapi import APIRouter, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse
from app.services.best_service import detect_image, detect_video
import io
import base64

router = APIRouter()

@router.post("/image")
async def predict_image_endpoint(file: UploadFile = File(...)):
    try:
        byte_stream, detections = detect_image(file)
        base64_data = base64.b64encode(byte_stream.getvalue()).decode("utf-8")
        return JSONResponse(content={
            "file": base64_data,
            "type": "image/jpeg",
            "detections": sorted(list(detections))
        })
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
def safe_base64_encode(byte_stream):
    return base64.b64encode(byte_stream.read()).decode("utf-8")

@router.post("/video")
async def predict_video_endpoint(file: UploadFile = File(...)):
    try:
        byte_stream, detections, mime_type = detect_video(file)
        base64_data = safe_base64_encode(byte_stream)
        return JSONResponse(content={
            "file": base64_data,
            "type": mime_type,
            "detections": sorted(list(detections))
        })
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))