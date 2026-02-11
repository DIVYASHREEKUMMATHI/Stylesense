from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import Optional
from backend.database import get_db
from backend.models.user import User, OutfitData, Recommendation
from backend.auth import get_admin_user

router = APIRouter(prefix="/api/admin", tags=["Admin"])


class OutfitCreate(BaseModel):
    name: str
    category: Optional[str] = ""
    gender: Optional[str] = ""
    occasion: Optional[str] = ""
    season: Optional[str] = ""
    colors: Optional[str] = ""
    price_range: Optional[str] = ""
    description: Optional[str] = ""
    trending: Optional[bool] = False


@router.get("/stats")
def get_stats(admin: User = Depends(get_admin_user), db: Session = Depends(get_db)):
    user_count = db.query(User).count()
    rec_count = db.query(Recommendation).count()
    outfit_count = db.query(OutfitData).count()
    return {"users": user_count, "recommendations": rec_count, "outfits": outfit_count}


@router.get("/users")
def get_users(admin: User = Depends(get_admin_user), db: Session = Depends(get_db)):
    users = db.query(User).all()
    return [{"id": u.id, "username": u.username, "email": u.email, "is_admin": u.is_admin, "created_at": u.created_at.isoformat() if u.created_at else None} for u in users]


@router.get("/outfits")
def get_outfits(admin: User = Depends(get_admin_user), db: Session = Depends(get_db)):
    outfits = db.query(OutfitData).all()
    return [{"id": o.id, "name": o.name, "category": o.category, "gender": o.gender, "occasion": o.occasion, "season": o.season, "colors": o.colors, "price_range": o.price_range, "description": o.description, "trending": o.trending} for o in outfits]


@router.post("/outfits")
def create_outfit(outfit: OutfitCreate, admin: User = Depends(get_admin_user), db: Session = Depends(get_db)):
    new_outfit = OutfitData(**outfit.dict())
    db.add(new_outfit)
    db.commit()
    db.refresh(new_outfit)
    return {"id": new_outfit.id, "name": new_outfit.name, "message": "Outfit created successfully"}


@router.delete("/outfits/{outfit_id}")
def delete_outfit(outfit_id: int, admin: User = Depends(get_admin_user), db: Session = Depends(get_db)):
    outfit = db.query(OutfitData).filter(OutfitData.id == outfit_id).first()
    if not outfit:
        raise HTTPException(status_code=404, detail="Outfit not found")
    db.delete(outfit)
    db.commit()
    return {"message": "Outfit deleted successfully"}
