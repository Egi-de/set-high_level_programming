#!/usr/bin/python3
"""Create the State California with the City San Francisco.

The script takes three arguments: the MySQL username, the MySQL
password and the database name. It creates the tables if needed, then
adds the city to the new state through the cities relationship, so a
single commit saves both objects.
"""
import sys

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from relationship_city import City
from relationship_state import Base, State


if __name__ == "__main__":
    engine = create_engine("mysql+mysqldb://{}:{}@localhost:3306/{}".format(
        sys.argv[1], sys.argv[2], sys.argv[3]), pool_pre_ping=True)
    Base.metadata.create_all(engine)
    session = sessionmaker(bind=engine)()

    california = State(name="California")
    california.cities.append(City(name="San Francisco"))
    session.add(california)
    session.commit()

    session.close()
