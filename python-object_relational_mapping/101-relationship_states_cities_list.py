#!/usr/bin/python3
"""List all State objects and their City objects.

The script takes three arguments: the MySQL username, the MySQL
password and the database name. It loads the states of hbtn_0e_101_usa
together with their cities in one query, then prints each state as
<id>: <name> followed by its cities, one per line after a tab, sorted
in ascending order by states.id and cities.id.
"""
import sys

from sqlalchemy import create_engine
from sqlalchemy.orm import contains_eager, sessionmaker

from relationship_city import City
from relationship_state import State


if __name__ == "__main__":
    engine = create_engine("mysql+mysqldb://{}:{}@localhost:3306/{}".format(
        sys.argv[1], sys.argv[2], sys.argv[3]), pool_pre_ping=True)
    session = sessionmaker(bind=engine)()

    states = (session.query(State)
              .outerjoin(State.cities)
              .options(contains_eager(State.cities))
              .order_by(State.id, City.id)
              .all())
    for state in states:
        print("{}: {}".format(state.id, state.name))
        for city in state.cities:
            print("\t{}: {}".format(city.id, city.name))

    session.close()
