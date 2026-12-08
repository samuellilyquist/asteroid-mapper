-- PostgreSQL schema matching the NASA Near-Earth Object (NEO) table queried by app.py
CREATE SCHEMA IF NOT EXISTS asteroids_hazardous;

CREATE TABLE IF NOT EXISTS asteroids_hazardous.nasa (
    id SERIAL PRIMARY KEY,
    "Name" TEXT NOT NULL,
    "Est Dia in KM(max)" DOUBLE PRECISION NOT NULL,
    "Semi Major Axis" DOUBLE PRECISION NOT NULL,
    "Mean Anomaly" DOUBLE PRECISION NOT NULL,
    "Relative Velocity km per sec" DOUBLE PRECISION NOT NULL,
    "Hazardous" BOOLEAN NOT NULL
);
