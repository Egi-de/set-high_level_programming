#!/usr/bin/python3
"""List all states whose name starts with an upper case N.

The script takes three arguments: the MySQL username, the MySQL
password and the database name. It reads the states table of
hbtn_0e_0_usa and prints the matching rows sorted in ascending order by
states.id. The name is compared as binary so that the match is case
sensitive and only an upper case N is accepted.
"""
import sys

import MySQLdb


if __name__ == "__main__":
    db = MySQLdb.connect(host="localhost", port=3306, user=sys.argv[1],
                         passwd=sys.argv[2], db=sys.argv[3], charset="utf8")
    cur = db.cursor()
    cur.execute("SELECT * FROM states "
                "WHERE CAST(name AS BINARY) LIKE 'N%' "
                "ORDER BY states.id ASC")
    for row in cur.fetchall():
        print(row)
    cur.close()
    db.close()
