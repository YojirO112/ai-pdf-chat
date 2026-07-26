from fastapi import UploadFile, FastAPI, File
app = FastAPI()


@app.get("/")
def root():
    return {"message": "AI PDF Chat Backend is Running"}

@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    pdf_bytes = await file.read()
    return {
        "filename": file.filename,
        "content-type": file.content_type,
        "headers": dict(file.headers),
        "size": len(pdf_bytes)
    }
# async def upload(file: UploadFile | File(None)):
#     if file is None:
#         return {"Message ": "No file uploaded"}
#     return {"filename": file.filename}