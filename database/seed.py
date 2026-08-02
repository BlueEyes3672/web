"""Seed MySQL laptops table from knowledge/laptops.json."""

from __future__ import annotations

import json
import sys
from pathlib import Path

import pymysql

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import config  # noqa: E402


CREATE_TABLE_SQL = """
CREATE TABLE IF NOT EXISTS laptops (
    id VARCHAR(64) PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    brand VARCHAR(64) NOT NULL,
    cpu VARCHAR(128) NOT NULL,
    gpu VARCHAR(128) NOT NULL,
    ram VARCHAR(32) NOT NULL,
    ssd VARCHAR(32) NOT NULL,
    screen DECIMAL(4, 1) NOT NULL,
    battery INT NOT NULL,
    price DECIMAL(6, 2) NOT NULL,
    category VARCHAR(64) NOT NULL,
    image VARCHAR(512) NOT NULL DEFAULT '',
    link VARCHAR(512) NOT NULL DEFAULT ''
) ENGINE=InnoDB
DEFAULT CHARSET=utf8mb4
COLLATE=utf8mb4_unicode_ci
"""


INSERT_SQL = """
INSERT INTO laptops (
    id,
    name,
    brand,
    cpu,
    gpu,
    ram,
    ssd,
    screen,
    battery,
    price,
    category,
    image,
    link
) VALUES (
    %(id)s,
    %(name)s,
    %(brand)s,
    %(cpu)s,
    %(gpu)s,
    %(ram)s,
    %(ssd)s,
    %(screen)s,
    %(battery)s,
    %(price)s,
    %(category)s,
    %(image)s,
    %(link)s
)
"""


def main() -> None:
    """Create the laptops table and reload data from the JSON seed file."""

    with config.LAPTOPS_JSON.open(encoding="utf-8") as handle:
        rows = json.load(handle)

    connection_options = {
        "host": config.MYSQL_HOST,
        "port": config.MYSQL_PORT,
        "user": config.MYSQL_USER,
        "password": config.MYSQL_PASSWORD,
        "database": config.MYSQL_DATABASE,
        "charset": "utf8mb4",
        "cursorclass": pymysql.cursors.DictCursor,
    }

    if config.MYSQL_SSL_CA:
        connection_options["ssl_ca"] = config.MYSQL_SSL_CA

    connection = pymysql.connect(**connection_options)

    try:
        with connection.cursor() as cursor:
            cursor.execute(CREATE_TABLE_SQL)
            cursor.execute("DELETE FROM laptops")

            for row in rows:
                cursor.execute(INSERT_SQL, row)

        connection.commit()

    finally:
        connection.close()

    print(
        f"Seeded {len(rows)} laptops "
        f"into {config.MYSQL_DATABASE}.laptops"
    )


if __name__ == "__main__":
    main()