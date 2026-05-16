import uuid
from sqlalchemy import Column, Integer, Enum, DateTime, ForeignKey
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.sql import func
from app.database import Base
import enum

class ScanStatusEnum(str, enum.Enum):
    queued = "queued"
    running = "running"
    completed = "completed"
    failed = "failed"

class Scan(Base):
    __tablename__ = "scans"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    project_id = Column(UUID(as_uuid=True), ForeignKey("projects.id", ondelete="CASCADE"))
    created_by = Column(UUID(as_uuid=True), ForeignKey("users.id"))
    status = Column(Enum(ScanStatusEnum), default=ScanStatusEnum.queued)
    targets = Column(JSONB, nullable=False) # list of IPs/CIDRs/domains
    config = Column(JSONB, nullable=False) # port ranges, modules enabled
    started_at = Column(DateTime(timezone=True), nullable=True)
    completed_at = Column(DateTime(timezone=True), nullable=True)
    asset_count = Column(Integer, default=0)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
