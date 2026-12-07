
import shutil
from pathlib import Path

from fastapi import FastAPI, HTTPException, UploadFile, File
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from rag_pipeline import generate_rag_answer
from process_document import process_document


app = FastAPI(
    title="Local RAG Chatbot API",
    description="Upload documents and ask questions",
    version="1.0.0"
)

UPLOAD_FOLDER = Path("uploaded_documents")
UPLOAD_FOLDER.mkdir(exist_ok=True)

STATIC_FOLDER = Path("static")

app.mount(
    "/static",
    StaticFiles(directory=str(STATIC_FOLDER)),
    name="static"
)


class QuestionRequest(BaseModel):
    question: str = Field(
        ...,
        min_length=1,
        description="Question about the uploaded document"
    )


@app.get("/")
def home():
    return FileResponse(STATIC_FOLDER / "index.html")


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "Local RAG Chatbot"
    }


@app.post("/upload")
async def upload_document(file: UploadFile = File(...)):

    if not file.filename or Path(file.filename).suffix.lower() != ".pdf":
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed"
        )

    safe_filename = Path(file.filename).name
    file_path = UPLOAD_FOLDER / safe_filename

    try:
        with file_path.open("wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        process_document(str(file_path))

        return {
            "message": "Document uploaded and processed successfully!",
            "document": safe_filename
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Document processing failed: {str(error)}"
        )

    finally:
        await file.close()


@app.post("/ask")
def ask_question(request: QuestionRequest):

    try:
        result = generate_rag_answer(request.question)

        return {
            "question": request.question,
            "answer": result["answer"],
            "sources": result["sources"]
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"An error occurred: {str(error)}"
        )
