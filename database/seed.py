"""Seed MySQL laptops table from knowledge/laptops.json."""

from __future__ import annotations

import json
import sys
from pathlib import Path

import pymysql

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import config  # noqa: E402


UPSERT_SQL = """
INSERT INTO laptops (
  id, name, brand, cpu, gpu, ram, ssd, screen, battery, price, category, image, link
) VALUES (
  %(id)s, %(name)s, %(brand)s, %(cpu)s, %(gpu)s, %(ram)s, %(ssd)s,
  %(screen)s, %(battery)s, %(price)s, %(category)s, %(image)s, %(link)s
)
ON DUPLICATE KEY UPDATE
  name = VALUES(name),
  brand = VALUES(brand),
  cpu = VALUES(cpu),
  gpu = VALUES(gpu),
  ram = VALUES(ram),
  ssd = VALUES(ssd),
  screen = VALUES(screen),
  battery = VALUES(battery),
  price = VALUES(price),
  category = VALUES(category),
  image = VALUES(image),
  link = VALUES(link)
"""


def main() -> None:
    """Merge catalog from JSON into MySQL (upsert; does not delete existing rows)."""
    with config.LAPTOPS_JSON.open(encoding="utf-8") as handle:
        rows = json.load(handle)

    connection = pymysql.connect(
        host=config.MYSQL_HOST,
        port=config.MYSQL_PORT,
        user=config.MYSQL_USER,
        password=config.MYSQL_PASSWORD,
        database=config.MYSQL_DATABASE,
        charset="utf8mb4",
        cursorclass=pymysql.cursors.DictCursor,
    )
    try:
        with connection.cursor() as cursor:
            for row in rows:
                cursor.execute(UPSERT_SQL, row)
        connection.commit()
    finally:
        connection.close()

    print(f"Merged {len(rows)} laptops into {config.MYSQL_DATABASE}.laptops")


if __name__ == "__main__":
    main()
