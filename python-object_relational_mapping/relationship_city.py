#!/usr/bin/python3
"""Define the City class, mapped to the MySQL table cities.

City is unchanged from model_city.py but inherits from the Base defined
in relationship_state, so it shares its metadata with the State class
that holds the cities relationship.
"""
from sqlalchemy import Column, ForeignKey, Integer, String

from relationship_state import Base


class City(Base):
    """Represent a city stored in the MySQL table cities.

    Attributes:
        id (int): the auto-generated, unique primary key of the city.
        name (str): the name of the city, at most 128 characters.
        state_id (int): the id of the state the city belongs to.
    """

    __tablename__ = "cities"

    id = Column(Integer, primary_key=True, autoincrement=True,
                nullable=False)
    name = Column(String(128), nullable=False)
    state_id = Column(Integer, ForeignKey("states.id"), nullable=False)
