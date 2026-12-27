from fastapi import APIRouter, UploadFile, File, HTTPException
import logging
from pathlib import Path

from app.models.schemas import UploadResponse

router = APIRouter(prefix="/upload", tags=["Upload"])
logger = logging.getLogger(__name__)

UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)


@router.post("", response_model=UploadResponse)
async def upload_file(file: UploadFile = File(...)):
    """Upload a file to the server."""
    try:
        # Keep only the file name, dropping any folder path such as ../
        safe_filename = Path(file.filename or "").name.replace(" ", "_")
        if safe_filename in ("", ".."):
            raise HTTPException(status_code=400, detail="Invalid file name")

        file_path = UPLOAD_DIR / safe_filename

        # Save file
        content = await file.read()
        with open(file_path, "wb") as f:
            f.write(content)

        logger.info(f"File uploaded successfully: {safe_filename}")

        return UploadResponse(
            filename=safe_filename,
            message="File uploaded successfully"
        )

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error uploading file: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to upload file")
