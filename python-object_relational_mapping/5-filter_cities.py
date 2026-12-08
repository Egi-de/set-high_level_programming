#!/usr/bin/python3
"""List all cities of the state given as argument.

The script takes four arguments: the MySQL username, the MySQL
password, the database name and the state name. It runs one query on
hbtn_0e_4_usa, with the state name passed as a parameter so the script
is safe from SQL injection, and prints the city names on one line,
separated by commas and sorted in ascending order by cities.id.
"""
import sys

import MySQLdb


if __name__ == "__main__":
    db = MySQLdb.connect(host="localhost", port=3306, user=sys.argv[1],
                         passwd=sys.argv[2], db=sys.argv[3], charset="utf8")
    cur = db.cursor()
    cur.execute("SELECT cities.name "
                "FROM cities JOIN states ON cities.state_id = states.id "
                "WHERE CAST(states.name AS BINARY) = %s "
                "ORDER BY cities.id ASC", (sys.argv[4],))
    print(", ".join(row[0] for row in cur.fetchall()))
    cur.close()
    db.close()
