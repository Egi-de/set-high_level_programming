#!/usr/bin/python3
"""Display the states whose name matches the argument, safely.

The script takes four arguments: the MySQL username, the MySQL
password, the database name and the state name to search. The state
name is passed to execute() as a separate parameter instead of being
pasted into the SQL text, so MySQLdb escapes it and the script is safe
from SQL injection.
"""
import sys

import MySQLdb


if __name__ == "__main__":
    db = MySQLdb.connect(host="localhost", port=3306, user=sys.argv[1],
                         passwd=sys.argv[2], db=sys.argv[3], charset="utf8")
    cur = db.cursor()
    cur.execute("SELECT * FROM states "
                "WHERE CAST(name AS BINARY) = %s "
                "ORDER BY states.id ASC", (sys.argv[4],))
    for row in cur.fetchall():
        print(row)
    cur.close()
    db.close()
