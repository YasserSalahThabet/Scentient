"""Device model — for pairing Scentient Studio mixer hardware."""

import uuid
from datetime import datetime

from sqlalchemy import Column, String, DateTime, Boolean, ForeignKey
from sqlalchemy.orm import relationship

from app.database import Base


class Device(Base):
    __tablename__ = "devices"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String, ForeignKey("users.id"), nullable=False)
    
    # Device identifiers
    device_name = Column(String, nullable=True)
    serial_number = Column(String, unique=True, nullable=False)
    firmware_version = Column(String, nullable=True)
    
    # Connection info
    last_ip_address = Column(String, nullable=True)
    is_online = Column(Boolean, default=False)
    is_active = Column(Boolean, default=True)
    
    # Cartridge status
    cartridge_levels = Column(String, nullable=True)  # JSON-encoded dict of cartridge levels
    
    paired_at = Column(DateTime, default=datetime.utcnow)
    last_seen_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    user = relationship("User", back_populates="devices")