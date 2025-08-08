from mysql.connector import pooling
from config import Settings

_settings = Settings()

# Connection pool for efficiency & stability
pool = pooling.MySQLConnectionPool(
    pool_name="car_growth_pool",
    pool_size=5,
    host=_settings.DB_HOST,
    port=_settings.DB_PORT,
    user=_settings.DB_USER,
    password=_settings.DB_PASSWORD,
    database=_settings.DB_NAME,
)

def get_conn():
    """Get a DB connection from the pool."""
    return pool.get_connection()
