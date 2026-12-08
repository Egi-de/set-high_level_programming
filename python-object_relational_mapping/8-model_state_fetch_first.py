#!/usr/bin/python3
"""Print the first State object from the database hbtn_0e_6_usa.

The script takes three arguments: the MySQL username, the MySQL
password and the database name. It asks the database for the state
with the lowest id only, without fetching all the states, and prints it
as <id>: <name>, or Nothing when the states table is empty.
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

    state = session.query(State).order_by(State.id).first()
    if state is None:
        print("Nothing")
    else:
        print("{}: {}".format(state.id, state.name))

    session.close()
