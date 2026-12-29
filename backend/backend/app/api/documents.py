from pathlib import Path
from uuid import uuid4

from fastapi import APIRouter, UploadFile, File, HTTPException

from backend.app.services.text_extractor import extract_text
from backend.app.services.chunker import chunk_text


router = APIRouter()

UPLOAD_DIR = Path("backend/uploads")
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

ALLOWED_EXTENSIONS = {".pdf", ".docx", ".txt"}
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10 MB

CHUNK_SIZE = 800
CHUNK_OVERLAP = 120


@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):

    
    extension = Path(file.filename or "").suffix.lower()

    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="Only PDF, DOCX and TXT files are supported."
        )

   
    file_id = str(uuid4())
    safe_filename = f"{file_id}{extension}"
    file_path = UPLOAD_DIR / safe_filename

    total_size = 0

   
    try:
        with file_path.open("wb") as buffer:

            while chunk := await file.read(1024 * 1024):

                total_size += len(chunk)

                if total_size > MAX_FILE_SIZE:
                    raise HTTPException(
                        status_code=413,
                        detail="File exceeds the 10 MB limit."
                    )

                buffer.write(chunk)

    except Exception:
        file_path.unlink(missing_ok=True)
        raise

    finally:
        await file.close()

    
    try:
        extracted_text = extract_text(str(file_path))

        
        chunks = chunk_text(
            extracted_text,
            chunk_size=CHUNK_SIZE,
            overlap=CHUNK_OVERLAP
        )

    except Exception as e:
        raise HTTPException(
            status_code=422,
            detail=f"Document processing failed: {str(e)}"
        )

    
    return {
        "message": "Document uploaded and processed successfully!",
        "file_id": file_id,
        "filename": file.filename,
        "stored_as": safe_filename,
        "size_bytes": total_size,

        "extraction_status": "success",
        "text_characters": len(extracted_text),
        "text_preview": extracted_text[:500],

        "chunking_status": "success",
        "chunk_count": len(chunks),
        "chunk_size": CHUNK_SIZE,
        "chunk_overlap": CHUNK_OVERLAP,

        "chunks_preview": [
            chunk[:150] for chunk in chunks[:2]
        ]
    }