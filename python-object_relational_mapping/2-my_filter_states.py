#!/usr/bin/python3
"""Display the states whose name matches the argument given.

The script takes four arguments: the MySQL username, the MySQL
password, the database name and the state name to search. The query is
built with format(), as the task requires, which means this script is
open to SQL injection; 3-my_safe_filter_states.py is the safe version.
"""
import sys

import MySQLdb


if __name__ == "__main__":
    db = MySQLdb.connect(host="localhost", port=3306, user=sys.argv[1],
                         passwd=sys.argv[2], db=sys.argv[3], charset="utf8")
    cur = db.cursor()
    query = ("SELECT * FROM states "
             "WHERE CAST(name AS BINARY) = '{}' "
             "ORDER BY states.id ASC").format(sys.argv[4])
    cur.execute(query)
    for row in cur.fetchall():
        print(row)
    cur.close()
    db.close()
