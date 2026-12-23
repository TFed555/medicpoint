from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, CheckConstraint, ForeignKey, Text, Table, Column, Integer    
from app.db.base import Base, IntPK, Str255

doctor_services_table = Table(
    "doctor_services",
    Base.metadata,
    Column("doctor_id", Integer, ForeignKey("doctors.id", ondelete="CASCADE"), primary_key=True ),
    Column("service_id", Integer, ForeignKey("services.id", ondelete="CASCADE"), primary_key=True)
)

class Doctor(Base):
    __tablename__ = "doctors"

    __table_args__ = (
            CheckConstraint("experience_years >= 0", name="experience_years_not_negative"),
    )   

    id: Mapped[IntPK]
    full_name: Mapped[Str255]
    specialization_id: Mapped[int] = mapped_column(ForeignKey("specializations.id"), index=True)
    specialization: Mapped["Specialization"] = relationship(
        "Specialization",
        lazy="raise"
    )
    experience_years: Mapped[int]
    description: Mapped[str | None] = mapped_column(Text)
    services: Mapped[list["Service"]] = relationship(
        secondary=doctor_services_table,
        lazy="raise"
    )

