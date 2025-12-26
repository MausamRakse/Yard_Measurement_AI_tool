from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from segmentation import SegmentationEngine
import shutil
import os
import uuid

app = FastAPI()

# Allow CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify the frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

engine = SegmentationEngine(mode="mock")

@app.get("/")
def read_root():
    return {"message": "Yard Measurement API is running"}

@app.get("/api/health")
def health_check():
    return {"status": "ok"}

@app.post("/api/analyze")
async def analyze_property(file: UploadFile = File(...)):
    # Save the file temporarily
    file_id = str(uuid.uuid4())
    temp_file_path = f"temp_{file_id}.jpg"
    
    try:
        with open(temp_file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
            
        # Process the image
        result = engine.segment_image(temp_file_path)
        
        # Cleanup
        os.remove(temp_file_path)
        
        return result
    except Exception as e:
        return HTTPException(status_code=500, detail=str(e))
