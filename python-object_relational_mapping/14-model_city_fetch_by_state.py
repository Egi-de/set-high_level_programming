#!/usr/bin/python3
"""Print all City objects from the database hbtn_0e_14_usa.

The script takes three arguments: the MySQL username, the MySQL
password and the database name. It joins each city to its state and
prints <state name>: (<city id>) <city name>, sorted in ascending order
by cities.id.
"""
import sys

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from model_city import City
from model_state import Base, State


if __name__ == "__main__":
    engine = create_engine("mysql+mysqldb://{}:{}@localhost:3306/{}".format(
        sys.argv[1], sys.argv[2], sys.argv[3]), pool_pre_ping=True)
    Base.metadata.create_all(engine)
    session = sessionmaker(bind=engine)()

    rows = (session.query(State, City)
            .join(City, City.state_id == State.id)
            .order_by(City.id)
            .all())
    for state, city in rows:
        print("{}: ({}) {}".format(state.name, city.id, city.name))

    session.close()
