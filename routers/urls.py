from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.responses import RedirectResponse
from sqlalchemy import update
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from auth import require_api_key
from database import get_db
from models import URL
from schemas import URLCreate, URLOut
from services.shortener import generate_short_code

router = APIRouter(tags=["links"], dependencies=[Depends(require_api_key)])
public_router = APIRouter(tags=["redirect"])

MAX_ATTEMPTS = 5


@router.post("/shorten", response_model=URLOut, status_code=status.HTTP_201_CREATED)
def create_short_url(payload: URLCreate, db: Session = Depends(get_db)):
    # The unique constraint on short_code decides: if two requests draw the
    # same code at the same time, the second insert fails and is retried
    for _ in range(MAX_ATTEMPTS):
        new_url = URL(short_code=generate_short_code(), original_url=str(payload.original_url))
        db.add(new_url)
        try:
            db.commit()
        except IntegrityError:
            db.rollback()
            continue
        db.refresh(new_url)
        return new_url

    raise HTTPException(status_code=503, detail="Could not generate a unique code, try again")


@router.get("/stats/{code}", response_model=URLOut)
def get_url_stats(code: str, db: Session = Depends(get_db)):
    url_entry = db.query(URL).filter_by(short_code=code).first()

    if url_entry is None:
        raise HTTPException(status_code=404, detail="Code not found")

    return url_entry


@public_router.get("/{code}")
def redirect_to_original(code: str, db: Session = Depends(get_db)):
    # Atomic increment in SQL: simultaneous clicks are all counted
    original_url = db.execute(
        update(URL)
        .where(URL.short_code == code)
        .values(click_count=URL.click_count + 1)
        .returning(URL.original_url)
    ).scalar_one_or_none()
    db.commit()

    if original_url is None:
        raise HTTPException(status_code=404, detail="Code not found")

    return RedirectResponse(url=original_url)
