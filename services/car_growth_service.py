from typing import List, Optional
from db.connection import get_conn
from models.car_growth import CarGrowth

def fetch_car_growth(from_year: int, to_year: int, state: Optional[str] = None) -> List[dict]:
    """
    Get rows where the record's period overlaps the requested range:
    row.year_to >= from_year AND row.year_from <= to_year
    Optional filter by state.
    """
    cnx = get_conn()
    cur = None
    try:
        cur = cnx.cursor(dictionary=True)
        sql = (
            "SELECT id, state, year_from, year_to, increased_cars_amount, growth_percentage "
            "FROM car_growth "
            "WHERE year_to >= %s AND year_from <= %s "
        )
        params = [from_year, to_year]

        if state:
            sql += "AND state = %s "
            params.append(state)

        sql += "ORDER BY year_from, id"

        cur.execute(sql, tuple(params))
        rows = cur.fetchall()
        return [CarGrowth.from_row(r).to_dict() for r in rows]
    finally:
        if cur:
            cur.close()
        cnx.close()
