from sqlalchemy import String, ForeignKey, DateTime, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.base import Base
from datetime import datetime

class Project(Base):
    __tablename__ = "projects"
    
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(100))
    parent_id: Mapped[int | None] = mapped_column(ForeignKey("projects.id"), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
    
    # Self-referential relationship для иерархии
    parent: Mapped["Project | None"] = relationship(
        back_populates="children", 
        remote_side=[id]
    )
    children: Mapped[list["Project"]] = relationship(back_populates="parent")
    
    tasks: Mapped[list["Task"]] = relationship(back_populates="project")