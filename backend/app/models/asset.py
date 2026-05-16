import uuid
from sqlalchemy import Column, String, Float, Enum, DateTime, ForeignKey
from sqlalchemy.dialects.postgresql import UUID, JSONB, INET
from sqlalchemy.sql import func
from app.database import Base
import enum

class RiskLevelEnum(str, enum.Enum):
    low = "low"
    medium = "medium"
    high = "high"
    critical = "critical"

class Asset(Base):
    __tablename__ = "assets"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    scan_id = Column(UUID(as_uuid=True), ForeignKey("scans.id", ondelete="CASCADE"))
    project_id = Column(UUID(as_uuid=True), ForeignKey("projects.id"))
    ip_address = Column(INET, nullable=True)
    hostname = Column(String(255), nullable=True)
    open_ports = Column(JSONB, nullable=True) # [{port, protocol, service, banner}]
    technologies = Column(JSONB, nullable=True) # [{name, version, category}]
    tls_info = Column(JSONB, nullable=True) # {valid, expiry, issuer, ciphers}
    http_meta = Column(JSONB, nullable=True) # {title, server, headers, status}
    screenshot_url = Column(String(500), nullable=True)
    risk_score = Column(Float, nullable=True) # 0.0 to 10.0
    risk_level = Column(Enum(RiskLevelEnum), nullable=True)
    owner_tag = Column(String(255), nullable=True)
    first_seen = Column(DateTime(timezone=True), server_default=func.now())
    last_seen = Column(DateTime(timezone=True), server_default=func.now())
