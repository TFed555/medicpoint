from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, CheckConstraint, Numeric, Text
from decimal import Decimal
from app.db.base import Base, IntPK

class Service(Base):
    __tablename__ = "services"

    __table_args__ = (
            CheckConstraint("duration_minutes > 0", name="duration_positive"),
            CheckConstraint("price >= 0", name="price_not_negative")
    )   

    id: Mapped[IntPK]
    name: Mapped[str] = mapped_column(String(100), unique=True)
    description: Mapped[str | None] = mapped_column(Text)
    duration_minutes: Mapped[int]
    price: Mapped[Decimal] = mapped_column(Numeric(10,2))

    