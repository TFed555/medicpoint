from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import ForeignKey, SmallInteger, CheckConstraint, UniqueConstraint
from app.db.base import Base, IntPK
import datetime as dt

class DoctorSchedule(Base):
    __tablename__ = 'doctors_chedule'

    __table_args__ = (
            CheckConstraint("weekday BETWEEN 0 and 6", name="weekday_in_range"),
            CheckConstraint("end_time > start_time", name="start_time_less_end_time")
    )   

    id: Mapped[IntPK]
    doctor_id: Mapped[int] = mapped_column(ForeignKey("doctors.id", ondelete='CASCADE'))
    weekday: Mapped[int] = mapped_column(SmallInteger)
    start_time: Mapped[dt.time]
    end_time: Mapped[dt.time]