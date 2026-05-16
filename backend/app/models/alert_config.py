import uuid
from sqlalchemy import Column, String, Boolean, Enum, ForeignKey
from sqlalchemy.dialects.postgresql import UUID, JSONB
from app.database import Base
import enum

class AlertTypeEnum(str, enum.Enum):
    email = "email"
    slack = "slack"
    discord = "discord"
    webhook = "webhook"

class AlertConfig(Base):
    __tablename__ = "alert_configs"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    org_id = Column(UUID(as_uuid=True), ForeignKey("organizations.id"))
    type = Column(Enum(AlertTypeEnum), nullable=False)
    config = Column(JSONB, nullable=False) # {url, email, channel, etc.}
    triggers = Column(JSONB, nullable=False) # {new_port, critical_cve, ssl_expiry, ...}
    enabled = Column(Boolean, default=True)
