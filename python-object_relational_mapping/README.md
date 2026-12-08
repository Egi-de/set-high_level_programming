# Python - Object-relational mapping

This project links Python to a MySQL database in two ways:

- **MySQLdb** (tasks 0 to 5): the scripts write the SQL themselves and run
  it with a cursor.
- **SQLAlchemy** (tasks 6 to 17): Python classes are mapped to tables, and
  SQLAlchemy builds the SQL from queries written in Python.

## Requirements

- Ubuntu 20.04 LTS, Python 3.8, MySQL 8.0
- MySQLdb 2.0.x (`mysqlclient`) and SQLAlchemy 1.4.x
- Every script takes the MySQL username, password and database name as
  its first three arguments and connects to `localhost` on port 3306.

## Tasks

| # | File | Description |
|---|------|-------------|
| 0 | `0-select_states.py` | Lists all states |
| 1 | `1-filter_states.py` | Lists states whose name starts with an upper case N |
| 2 | `2-my_filter_states.py` | Lists states matching a name, query built with `format()` (open to SQL injection) |
| 3 | `3-my_safe_filter_states.py` | Same search, safe from SQL injection with a query parameter |
| 4 | `4-cities_by_state.py` | Lists all cities with their state, in one query |
| 5 | `5-filter_cities.py` | Lists the cities of one state, safe from SQL injection |
| 6 | `model_state.py` | `State` class and `Base`, mapped to the `states` table |
| 7 | `7-model_state_fetch_all.py` | Lists all `State` objects |
| 8 | `8-model_state_fetch_first.py` | Prints the first `State`, or `Nothing` |
| 9 | `9-model_state_filter_a.py` | Lists states whose name contains `a` |
| 10 | `10-model_state_my_get.py` | Prints the id of a state by name, or `Not found` |
| 11 | `11-model_state_insert.py` | Adds the state Louisiana and prints its id |
| 12 | `12-model_state_update_id_2.py` | Renames the state with id 2 to New Mexico |
| 13 | `13-model_state_delete_a.py` | Deletes states whose name contains `a` |
| 14 | `model_city.py`, `14-model_city_fetch_by_state.py` | `City` class, then lists cities with their state |
| 15 | `relationship_state.py`, `relationship_city.py`, `100-relationship_states_cities.py` | `State.cities` relationship with cascade delete; creates California with San Francisco |
| 16 | `101-relationship_states_cities_list.py` | Lists states with their cities in one query |
| 17 | `102-relationship_cities_states_list.py` | Lists cities with their state in one query, through `City.state` |
