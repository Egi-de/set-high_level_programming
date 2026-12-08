#!/usr/bin/python3
"""Define the State class with a relationship to its cities.

This is model_state.py with one addition: the cities attribute links a
State to its City objects. Deleting a State also deletes its cities,
and each City can reach its State through the state attribute.
"""
from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()


class State(Base):
    """Represent a state stored in the MySQL table states.

    Attributes:
        id (int): the auto-generated, unique primary key of the state.
        name (str): the name of the state, at most 128 characters.
        cities (list): the City objects linked to the state. They are
            deleted together with the state, and each one links back
            to the state through City.state.
    """

    __tablename__ = "states"

    id = Column(Integer, primary_key=True, autoincrement=True,
                nullable=False)
    name = Column(String(128), nullable=False)
    cities = relationship("City", backref="state",
                          cascade="all, delete-orphan")
