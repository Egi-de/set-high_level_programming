#!/usr/bin/python3
"""Print the id of the State object with the name given as argument.

The script takes four arguments: the MySQL username, the MySQL
password, the database name and the state name to search. SQLAlchemy
sends the name as a bound parameter, so the search is safe from SQL
injection. It prints the state id, or Not found when no state has that
name.
"""
import sys

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from model_state import Base, State


if __name__ == "__main__":
    engine = create_engine("mysql+mysqldb://{}:{}@localhost:3306/{}".format(
        sys.argv[1], sys.argv[2], sys.argv[3]), pool_pre_ping=True)
    Base.metadata.create_all(engine)
    session = sessionmaker(bind=engine)()

    state = session.query(State).filter(State.name == sys.argv[4]).first()
    if state is None:
        print("Not found")
    else:
        print(state.id)

    session.close()
