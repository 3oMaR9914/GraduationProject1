from sqlalchemy import Column, Integer, String, TIMESTAMP, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql.expression import text 

from database import Base 


class User(Base):
    __tablename__ = "users"
    
    id          = Column(Integer,                   nullable=False, primary_key=True)
    email       = Column(String,                    nullable=False, unique=True)
    password    = Column(String,                    nullable=False)
    first_name  = Column(String,                    nullable=False)
    last_name   = Column(String,                    nullable=False)
    birthday    = Column(TIMESTAMP(timezone=True),  nullable=False)
    created_at  = Column(TIMESTAMP(timezone=True),  nullable=False, server_default=text('now()'))



class Task(Base):
    __tablename__ = "tasks"
    
    id          = Column(Integer,                                               nullable=False, primary_key=True)
    user_id     = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"),   nullable=False)
    title       = Column(String,                                                nullable=False)
    type        = Column(String,                                                nullable=False)
    description = Column(String,                                                nullable=False, server_default="")
    status      = Column(String,                                                nullable=False)
    importance  = Column(String,                                                nullable=False)
    deadline    = Column(TIMESTAMP(timezone=True),                              nullable=False)
    added_at    = Column(TIMESTAMP(timezone=True),                              nullable=False, server_default=text("now()"))
    
    owner = relationship("User")