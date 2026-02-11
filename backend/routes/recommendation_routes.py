from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import Optional, List
import json
from backend.database import get_db
from backend.models.user import User, Recommendation, Favorite
from backend.auth import get_current_user
from backend.ml.recommendation_engine import recommendation_engine

router = APIRouter(prefix="/api/recommendations", tags=["Recommendations"])


class RecommendationRequest(BaseModel):
    gender: str
    age_group: str
    skin_tone: str
    body_type: str
    occasion: str
    budget: Optional[str] = "medium"
    weather: Optional[str] = "mild"


@router.post("/generate")
def generate_recommendation(req: RecommendationRequest, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    try:
        result = recommendation_engine.get_recommendation(
            gender=req.gender,
            age_group=req.age_group,
            skin_tone=req.skin_tone,
            body_type=req.body_type,
            occasion=req.occasion,
            budget=req.budget,
            weather=req.weather,
        )

        rec = Recommendation(
            user_id=current_user.id,
            gender=req.gender,
            age_group=req.age_group,
            skin_tone=req.skin_tone,
            body_type=req.body_type,
            occasion=req.occasion,
            budget=req.budget,
            weather=req.weather,
            outfits=json.dumps(result["outfits"]),
            colors=json.dumps(result["color_recommendations"]),
            accessories=json.dumps(result["accessories"]),
            styling_tips=json.dumps(result["styling_tips"]),
            outfit_description=json.dumps(result["outfit_descriptions"]),
        )
        db.add(rec)
        db.commit()
        db.refresh(rec)

        result["id"] = rec.id
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/history")
def get_history(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    recs = db.query(Recommendation).filter(Recommendation.user_id == current_user.id).order_by(Recommendation.created_at.desc()).limit(20).all()
    results = []
    for r in recs:
        results.append({
            "id": r.id,
            "gender": r.gender,
            "age_group": r.age_group,
            "skin_tone": r.skin_tone,
            "body_type": r.body_type,
            "occasion": r.occasion,
            "budget": r.budget,
            "weather": r.weather,
            "outfits": json.loads(r.outfits) if r.outfits else [],
            "colors": json.loads(r.colors) if r.colors else {},
            "accessories": json.loads(r.accessories) if r.accessories else [],
            "styling_tips": json.loads(r.styling_tips) if r.styling_tips else [],
            "outfit_description": json.loads(r.outfit_description) if r.outfit_description else [],
            "created_at": r.created_at.isoformat() if r.created_at else None,
        })
    return results


@router.get("/trending")
def get_trending():
    return recommendation_engine.get_trending()


@router.post("/favorite/{recommendation_id}")
def toggle_favorite(recommendation_id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    existing = db.query(Favorite).filter(
        Favorite.user_id == current_user.id,
        Favorite.recommendation_id == recommendation_id
    ).first()

    if existing:
        db.delete(existing)
        db.commit()
        return {"status": "removed", "message": "Removed from favorites"}
    else:
        fav = Favorite(user_id=current_user.id, recommendation_id=recommendation_id)
        db.add(fav)
        db.commit()
        return {"status": "added", "message": "Added to favorites"}


@router.get("/favorites")
def get_favorites(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    favs = db.query(Favorite).filter(Favorite.user_id == current_user.id).all()
    fav_ids = [f.recommendation_id for f in favs]

    recs = db.query(Recommendation).filter(Recommendation.id.in_(fav_ids)).all()
    results = []
    for r in recs:
        results.append({
            "id": r.id,
            "gender": r.gender,
            "occasion": r.occasion,
            "outfits": json.loads(r.outfits) if r.outfits else [],
            "colors": json.loads(r.colors) if r.colors else {},
            "accessories": json.loads(r.accessories) if r.accessories else [],
            "styling_tips": json.loads(r.styling_tips) if r.styling_tips else [],
            "outfit_description": json.loads(r.outfit_description) if r.outfit_description else [],
            "created_at": r.created_at.isoformat() if r.created_at else None,
        })
    return results
