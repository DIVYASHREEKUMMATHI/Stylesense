from sqlalchemy import Column, Integer, String, Boolean, DateTime, Float
from sqlalchemy.orm import relationship
from datetime import datetime
from backend.database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    is_admin = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    recommendations = relationship("Recommendation", back_populates="user")
    favorites = relationship("Favorite", back_populates="user")


class Recommendation(Base):
    __tablename__ = "recommendations"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, nullable=False)
    gender = Column(String)
    age_group = Column(String)
    skin_tone = Column(String)
    body_type = Column(String)
    occasion = Column(String)
    budget = Column(String)
    weather = Column(String)
    outfits = Column(String)
    colors = Column(String)
    accessories = Column(String)
    styling_tips = Column(String)
    outfit_description = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="recommendations",
                        foreign_keys=[user_id],
                        primaryjoin="Recommendation.user_id == User.id")


class Favorite(Base):
    __tablename__ = "favorites"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, nullable=False)
    recommendation_id = Column(Integer, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="favorites",
                        foreign_keys=[user_id],
                        primaryjoin="Favorite.user_id == User.id")


class OutfitData(Base):
    __tablename__ = "outfit_data"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    category = Column(String)
    gender = Column(String)
    occasion = Column(String)
    season = Column(String)
    colors = Column(String)
    price_range = Column(String)
    description = Column(String)
    trending = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)
