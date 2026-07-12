import datetime
from sqlalchemy import String, Integer, Float, ForeignKey, DateTime, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database import Base

class Product(Base):
    __tablename__ = "products"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    sku: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
    category: Mapped[str] = mapped_column(String(100), nullable=False)
    price: Mapped[float] = mapped_column(Float, nullable=False)
    stock: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)

class CustomerSegment(Base):
    __tablename__ = "customer_segments"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(100), unique=True, nullable=False) # e.g., "Tech Enthusiasts"
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    demographics: Mapped[str] = mapped_column(Text, nullable=False) # Store simple JSON string descriptor

class ShelfEvent(Base):
    __tablename__ = "shelf_events"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    shelf_id: Mapped[str] = mapped_column(String(50), nullable=False) # Identifier for the digital display screen
    event_type: Mapped[str] = mapped_column(String(50), nullable=False) # e.g., "proximity", "dwell", "interaction"
    payload: Mapped[str] = mapped_column(Text, nullable=False) # Raw stringified payload context or raw telemetry
    created_at: Mapped[datetime.datetime] = mapped_column(
        DateTime, 
        default=lambda: datetime.datetime.now(datetime.timezone.utc), 
        nullable=False
    )