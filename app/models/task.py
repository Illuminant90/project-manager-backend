from sqlalchemy import String, ForeignKey, DateTime, Enum, JSON, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.base import Base
from datetime import datetime
import enum

class TaskStatus(str, enum.Enum):
    NEW = "new"
    PROGRESS = "progress"
    DONE = "done"

class TaskType(str, enum.Enum):
    MANAGER = "manager"
    TECHNICAL = "technical"

class Task(Base):
    __tablename__ = "tasks"
    
    id: Mapped[int] = mapped_column(primary_key=True)
    project_id: Mapped[int] = mapped_column(ForeignKey("projects.id"))
    title: Mapped[str] = mapped_column(String(200))
    status: Mapped[TaskStatus] = mapped_column(Enum(TaskStatus), default=TaskStatus.NEW)
    task_type: Mapped[TaskType] = mapped_column(Enum(TaskType))
    
    # Гибкое поле для специфичных данных (JSONB в PostgreSQL)
    type_specific_data: Mapped[dict | None] = mapped_column(JSON, nullable=True)
    
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
    status_changed_at: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)
    creator_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    
    project: Mapped["Project"] = relationship(back_populates="tasks")
    creator: Mapped["User"] = relationship(back_populates="tasks")