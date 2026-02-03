from sqlmodel import SQLModel, Field, Relationship
from datetime import datetime
from typing import Optional, List

#students/people, robots, bookings, logs, 


class User(SQLModel, table=True):
    #gtid, email, bookings, loan agreement
    id: int | None = Field(default=None, primary_key=True)

    name: str
    gt_id: str = Field(index=True, unique=True)
    email: str

    is_ta: bool = False
    did_form: bool = False

    bookings: List["Booking"] = Relationship(back_populates="user")
    loans: list["Loan"] = Relationship(back_populates="user") 


class TimeSlot(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)

    slot_type: str
    # Can either be oh or overnight

    start_at: datetime
    end_at: datetime

    capacity: int 

    status: str = "active"
    # Can either be cancelled or active

    bookings: List["Booking"] = Relationship(back_populates="slot")

    
class Booking(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)

    status: str = "active"

    user: User = Relationship(back_populates="bookings")
    user_id: int = Field(foreign_key="user.id")

    slot: TimeSlot = Relationship(back_populates="bookings")
    slot_id: int = Field(foreign_key="timeslot.id")

    loans: List["Loan"] = Relationship(back_populates="booking")

class Robot(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)

    name: str

    operational: bool

    loans: List["Loan"] = Relationship(back_populates="robot")

class Loan(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)

    checkout_time: datetime
    check_in_time: datetime | None = None

    due_at: datetime

    notes: str | None = None

    user_id: int = Field(foreign_key="user.id")
    robot_id: int = Field(foreign_key="robot.id")

    user: User = Relationship(back_populates="loans")
    robot: Robot = Relationship(back_populates="loans")

    booking_id: int | None = Field(foreign_key="booking.id")
    booking: Booking | None = Relationship(back_populates="loans")
