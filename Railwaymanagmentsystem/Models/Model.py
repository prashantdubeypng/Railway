from sqlalchemy import ForeignKey, String, create_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship
from typing import List
from datetime import datetime
class Base(DeclarativeBase):
    pass

class User(Base):
    __tablename__ = "user_table"
    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(String(50))
    
    # One User -> Many Tickets
    tickets: Mapped[List["Ticket"]] = relationship(back_populates="user")

class Ticket(Base):
    __tablename__ = "ticket_table"
    
    # Primary Key
    id: Mapped[int] = mapped_column(primary_key=True)
    
    # Trip Details
    passenger_name: Mapped[str] = mapped_column(String(100))
    source_place: Mapped[str] = mapped_column(String(50))
    destination_place: Mapped[str] = mapped_column(String(50))
    booking_status: Mapped[str] = mapped_column(String(20), default="Confirmed") # e.g., Confirmed, Cancelled
    price: Mapped[float] = mapped_column(Float, nullable=True)
    booked_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    # Foreign Keys (The "Many" side)
    user_id: Mapped[int] = mapped_column(ForeignKey("user_table.id"))
    train_id: Mapped[int] = mapped_column(ForeignKey("train_table.id"))

    # Relationships (Allows Python access like ticket.user or ticket.train)
    user: Mapped["User"] = relationship(back_populates="tickets")
    train: Mapped["Train"] = relationship(back_populates="tickets")
class Train(Base):
    __tablename__ = "train_table"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(50))
    TrainNo:Mapped[int]=mapped_column(int)
    # Foreign Key linking Train to Ticket
    ticket_id: Mapped[int] = mapped_column(ForeignKey("ticket_table.id"))
    ticket: Mapped["Ticket"] = relationship(back_populates="trains")
