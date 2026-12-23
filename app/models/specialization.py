from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String
from app.db.base import Base, IntPK

class Specialization(Base):
    __tablename__ = "specializations"

    id: Mapped[IntPK]
    name: Mapped[str] = mapped_column(String(100), unique=True)