#!/usr/bin/python3
"""Define the State class and the Base instance used by all models.

State is mapped by SQLAlchemy to the MySQL table states. Every other
model of the project inherits from the same Base, so that
Base.metadata knows about all the tables.
"""
from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import declarative_base

Base = declarative_base()


class State(Base):
    """Represent a state stored in the MySQL table states.

    Attributes:
        id (int): the auto-generated, unique primary key of the state.
        name (str): the name of the state, at most 128 characters.
    """

    __tablename__ = "states"

    id = Column(Integer, primary_key=True, autoincrement=True,
                nullable=False)
    name = Column(String(128), nullable=False)
