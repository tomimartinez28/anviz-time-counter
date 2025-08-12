from fastapi import FastAPI, UploadFile, File
from fastapi.responses import JSONResponse
import pandas as pd
from io import BytesIO
from process_excel import process_file
app = FastAPI()

@app.post("/process")
async def process_excel(file: UploadFile = File(...)):
    try:
        # Just return file info for testing
        content = await file.read()
        df = pd.read_excel(BytesIO(content))
        processed_df = process_file(df)
        
        
        return {
            "message": "File received successfully",
            "filename": file.filename,
            "content_type": file.content_type,
            "size": len(content)
        }
    except Exception as e:
        return JSONResponse(
            status_code=500,
            content={"error": str(e)}
        )

@app.get("/")
async def root():
    return {"message": "FastAPI service is running"}