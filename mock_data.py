"""Deterministic synthetic Near-Earth Object (NEO) generator for offline demos."""

import random


def generate_mock_asteroids(count: int = 220, seed: int = 42) -> list[dict]:
    """Return synthetic asteroid records matching the /api/asteroids JSON schema.

    Hazardous objects cluster near 1.0 AU (Earth's orbital distance), while
    non-hazardous objects span a broader orbital range.
    """
    rng = random.Random(seed)
    asteroids = []

    for idx in range(1, count + 1):
        is_hazardous = idx <= int(count * 0.25)

        if is_hazardous:
            semi_major_axis = round(rng.gauss(1.02, 0.12), 4)
            semi_major_axis = max(0.75, min(1.35, semi_major_axis))
            size_km = round(rng.uniform(0.14, 4.8), 3)
            velocity = round(rng.uniform(12.0, 42.0), 2)
        else:
            semi_major_axis = round(rng.uniform(0.45, 3.15), 4)
            # Mix mostly smaller rocks with occasional larger bodies up to ~8.5 km
            if rng.random() < 0.08:
                size_km = round(rng.uniform(3.0, 8.5), 3)
            else:
                size_km = round(rng.uniform(0.02, 2.2), 3)
            velocity = round(rng.uniform(4.5, 39.0), 2)

        year = rng.randint(1995, 2026)
        letter1 = rng.choice("ABCDEFGHJKLMNPQRSTUVWXY")
        letter2 = rng.choice("ABCDEFGHJKLMNPQRSTUVWXYZ")
        suffix = rng.randint(1, 99)

        asteroids.append({
            "name": f"({year} {letter1}{letter2}{suffix}) [Sample]",
            "size_km": size_km,
            "semi_major_axis": semi_major_axis,
            "mean_anomaly": round(rng.uniform(0.0, 360.0), 2),
            "relative_velocity": velocity,
            "hazardous": "true" if is_hazardous else "false",
        })

    rng.shuffle(asteroids)
    return asteroids
