"""Seed a local PostgreSQL database with synthetic asteroid data for testing."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import psycopg
from mock_data import generate_mock_asteroids


def seed_database() -> None:
    """Create the schema/table if needed and insert synthetic NEO records."""
    conn = psycopg.connect(
        host=os.getenv("DB_HOST", "localhost"),
        port=os.getenv("DB_PORT", "5432"),
        dbname=os.getenv("DB_NAME", "space"),
        user=os.getenv("DB_USR", "postgres"),
        password=os.getenv("PW", ""),
    )

    schema_path = os.path.join(os.path.dirname(__file__), "schema.sql")
    with open(schema_path, "r", encoding="utf-8") as f:
        schema_sql = f.read()

    records = generate_mock_asteroids()
    insert_sql = """
        INSERT INTO asteroids_hazardous.nasa (
            "Name",
            "Est Dia in KM(max)",
            "Semi Major Axis",
            "Mean Anomaly",
            "Relative Velocity km per sec",
            "Hazardous"
        ) VALUES (%s, %s, %s, %s, %s, %s);
    """

    with conn:
        with conn.cursor() as cur:
            cur.execute(schema_sql)
            cur.execute("TRUNCATE TABLE asteroids_hazardous.nasa;")
            for item in records:
                cur.execute(
                    insert_sql,
                    (
                        item["name"],
                        item["size_km"],
                        item["semi_major_axis"],
                        item["mean_anomaly"],
                        item["relative_velocity"],
                        item["hazardous"] == "true",
                    ),
                )
    conn.close()
    print(f"Seeded {len(records)} synthetic asteroid records into PostgreSQL.")


if __name__ == "__main__":
    seed_database()
