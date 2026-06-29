from datetime import datetime

from sqlalchemy import (
    Column,
    Integer,
    String,
    DateTime,
    Float,
    Text,
    ForeignKey, JSON
)

from sqlalchemy.orm import relationship

from app.database.base import Base


class User(Base):

    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String(100), nullable=False)

    email = Column(String(150), unique=True, nullable=False)

    password_hash = Column(String(255), nullable=False)

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )

    # One user -> Many analyses
    analyses = relationship(
        "Analysis",
        back_populates="user",
        cascade="all, delete-orphan"
    )


class Analysis(Base):

    __tablename__ = "analysis"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False
    )

    symptoms = Column(Text, nullable=False)

    prediction = Column(String(100), nullable=False)

    confidence = Column(Float, nullable=False)

    summary = Column(Text)

    # ⭐ NEW
    analysis_json = Column(JSON)

    # ⭐ NEW
    counterfactuals_json = Column(JSON)

    # ⭐ Optional but recommended
    model_version = Column(
        String(50),
        default="BioBERT v1"
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )

    user = relationship(
        "User",
        back_populates="analyses"
    )