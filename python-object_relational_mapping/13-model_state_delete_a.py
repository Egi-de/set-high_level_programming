#!/usr/bin/python3
"""Delete all State objects whose name contains the letter a.

The script takes three arguments: the MySQL username, the MySQL
password and the database name. It finds the matching states in
hbtn_0e_6_usa, deletes each one and commits the change.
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

    for state in session.query(State).filter(State.name.like("%a%")).all():
        session.delete(state)
    session.commit()

    session.close()
