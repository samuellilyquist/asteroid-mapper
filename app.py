import os
import logging
from flask import Flask, render_template, jsonify

from mock_data import generate_mock_asteroids

# Setup Logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

app = Flask(__name__)


def use_mock_data() -> bool:
    """Return True when offline demo mode is enabled or DB credentials are unset."""
    flag = os.getenv("USE_MOCK_DATA", "").strip().lower()
    if flag in {"1", "true", "yes"}:
        return True
    if flag in {"0", "false", "no"}:
        return False
    # Default to mock data when no database credentials are configured.
    return not (os.getenv("DB_USR") and os.getenv("PW"))


def get_db_connection():
    try:
        import psycopg
        from psycopg.rows import dict_row

        pw = os.getenv(r'PW')
        usr = os.getenv(r'DB_USR')
        host = os.getenv('DB_HOST', 'marigold.csse.uwplatt.edu')
        port = os.getenv('DB_PORT', '5432')
        dbname = os.getenv('DB_NAME', 'space')

        if not pw or not usr:
            logger.error(
                "CRITICAL: Missing PW or DB_USR. Set them in your environment, "
                "or set USE_MOCK_DATA=true for offline demo mode."
            )
            raise ValueError("Environment variables not found.")

        conn = psycopg.connect(
            host=host,
            dbname=dbname,
            user=usr,
            port=port,
            password=pw,
            row_factory=dict_row
        )
        return conn
    except Exception as e:
        logger.error(f"Database connection failed: {e}")
        raise

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/api/asteroids')
def get_asteroids():
    """Securely fetch a stratified random set of asteroid data."""
    if use_mock_data():
        asteroids = generate_mock_asteroids()
        logger.info(f"Serving {len(asteroids)} synthetic asteroids (mock demo mode).")
        return jsonify(asteroids)

    conn = None
    try:
        conn = get_db_connection()
        with conn.cursor() as cur:

            safe_min_size = 0.001

            secure_query = """
                (SELECT 
                    "Name"::text AS name, 
                    "Est Dia in KM(max)"::float AS size_km, 
                    "Semi Major Axis"::float AS semi_major_axis, 
                    "Mean Anomaly"::float AS mean_anomaly,
                    "Relative Velocity km per sec"::float AS relative_velocity,
                    "Hazardous"::text AS hazardous
                FROM asteroids_hazardous.nasa
                WHERE "Est Dia in KM(max)" > %s
                  AND "Semi Major Axis" IS NOT NULL
                  AND "Hazardous"::text IN ('t', 'true', 'True', '1')
                ORDER BY RANDOM()
                )

                UNION ALL

                (SELECT 
                    "Name"::text AS name, 
                    "Est Dia in KM(max)"::float AS size_km, 
                    "Semi Major Axis"::float AS semi_major_axis, 
                    "Mean Anomaly"::float AS mean_anomaly,
                    "Relative Velocity km per sec"::float AS relative_velocity,
                    "Hazardous"::text AS hazardous
                FROM asteroids_hazardous.nasa
                WHERE "Est Dia in KM(max)" > %s
                  AND "Semi Major Axis" IS NOT NULL
                  AND "Hazardous"::text IN ('f', 'false', 'False', '0')
                ORDER BY RANDOM()
                );
            """

            cur.execute(secure_query, (safe_min_size, safe_min_size))
            asteroids = cur.fetchall()

            logger.info(f"Successfully retrieved {len(asteroids)} random asteroids.")
            return jsonify(asteroids)

    except Exception as e:
        logger.error(f"Query error: {e}")
        return jsonify({"error": "Failed to retrieve data"}), 500
    finally:
        if conn:
            conn.close()

if __name__ == '__main__':
    app.run(debug=True, port=5000)