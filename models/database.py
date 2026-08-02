"""Data access for laptops — MySQL-backed catalog."""

from __future__ import annotations

import logging
from typing import Any

import pymysql
from pymysql.connections import Connection

import config
from models.laptop import Laptop

logger = logging.getLogger(__name__)

SELECT_ALL = """
SELECT id, name, brand, cpu, gpu, ram, ssd, screen, battery, price, category, image, link
FROM laptops
ORDER BY name
"""

SELECT_BY_ID = """
SELECT id, name, brand, cpu, gpu, ram, ssd, screen, battery, price, category, image, link
FROM laptops
WHERE id = %s
LIMIT 1
"""


class Database:
    """Model module for laptop catalog and comparison data."""

    def ping(self) -> bool:
        """Return True when MySQL accepts a connection."""
        try:
            connection = self._connect()
            try:
                with connection.cursor() as cursor:
                    cursor.execute("SELECT 1")
                    cursor.fetchone()
            finally:
                connection.close()
            return True
        except pymysql.MySQLError:
            logger.exception("MySQL ping failed")
            return False

    def get_all_laptops(self) -> list[Laptop]:
        """Return all catalog laptops from MySQL."""
        connection = self._connect()
        try:
            with connection.cursor() as cursor:
                cursor.execute(SELECT_ALL)
                rows = cursor.fetchall()
        finally:
            connection.close()
        return [self._row_to_laptop(row) for row in rows]

    def get_by_id(self, laptop_id: str) -> Laptop | None:
        """Return one laptop by id, or None."""
        connection = self._connect()
        try:
            with connection.cursor() as cursor:
                cursor.execute(SELECT_BY_ID, (laptop_id,))
                row = cursor.fetchone()
        finally:
            connection.close()
        if row is None:
            return None
        return self._row_to_laptop(row)

    def find(
        self,
        category: str | None = None,
        budget: float | None = None,
        brand: str | None = None,
    ) -> list[Laptop]:
        """Filter laptops by category, max budget (triệu), and optional brand."""
        clauses: list[str] = []
        params: list[Any] = []

        if category:
            clauses.append("category = %s")
            params.append(category)
        if budget is not None:
            clauses.append("price <= %s")
            params.append(budget)
        if brand and brand != "Không quan trọng":
            clauses.append("brand = %s")
            params.append(brand)

        sql = SELECT_ALL.strip()
        if clauses:
            sql = sql.replace("ORDER BY name", f"WHERE {' AND '.join(clauses)} ORDER BY name")

        connection = self._connect()
        try:
            with connection.cursor() as cursor:
                cursor.execute(sql, params)
                rows = cursor.fetchall()
        finally:
            connection.close()

        results = [self._row_to_laptop(row) for row in rows]

        # If brand filter emptied the set, retry without brand (same as JSON phase).
        if brand and brand != "Không quan trọng" and not results:
            return self.find(category=category, budget=budget, brand=None)
        return results

    def compare_laptops(self, id_a: str, id_b: str) -> dict:
        """
        Build comparison data for two laptop ids.

        Returns name_a, name_b, rows, and optional error — no View/page context.
        """
        return self._build_compare_table(id_a, id_b)

    def _connect(self) -> Connection:
        try:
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

            return pymysql.connect(**connection_options)

        except pymysql.MySQLError:
            logger.exception("Cannot connect to MySQL")
            raise

    def _row_to_laptop(self, row: dict) -> Laptop:
        return Laptop.from_dict(
            {
                "id": row["id"],
                "name": row["name"],
                "brand": row["brand"],
                "cpu": row["cpu"],
                "gpu": row["gpu"],
                "ram": row["ram"],
                "ssd": row["ssd"],
                "screen": float(row["screen"]),
                "battery": int(row["battery"]),
                "price": float(row["price"]),
                "category": row["category"],
                "image": row["image"] or "",
                "link": row["link"] or "",
            }
        )

    def _build_compare_table(self, id_a: str, id_b: str) -> dict:
        laptop_a = self.get_by_id(id_a)
        laptop_b = self.get_by_id(id_b)

        if laptop_a is None or laptop_b is None:
            return {"error": "Không tìm thấy một trong hai laptop đã chọn."}
        if laptop_a.id == laptop_b.id:
            return {"error": "Vui lòng chọn hai laptop khác nhau."}

        rows = [
            self._row("CPU", laptop_a.cpu, laptop_b.cpu, None),
            self._row("GPU", laptop_a.gpu, laptop_b.gpu, self._gpu_winner(laptop_a, laptop_b)),
            self._row("RAM", laptop_a.ram, laptop_b.ram, self._ram_winner(laptop_a, laptop_b)),
            self._row("SSD", laptop_a.ssd, laptop_b.ssd, self._ssd_winner(laptop_a, laptop_b)),
            self._row(
                "Pin",
                f"{laptop_a.battery} giờ",
                f"{laptop_b.battery} giờ",
                "a" if laptop_a.battery > laptop_b.battery else (
                    "b" if laptop_b.battery > laptop_a.battery else None
                ),
            ),
            self._row(
                "Giá",
                f"{laptop_a.price:.1f} triệu",
                f"{laptop_b.price:.1f} triệu",
                "a" if laptop_a.price < laptop_b.price else (
                    "b" if laptop_b.price < laptop_a.price else None
                ),
            ),
        ]

        return {
            "name_a": laptop_a.name,
            "name_b": laptop_b.name,
            "rows": rows,
            "error": None,
        }

    def _row(self, label: str, value_a: str, value_b: str, winner: str | None) -> dict:
        return {
            "label": label,
            "value_a": value_a,
            "value_b": value_b,
            "winner": winner,
        }

    def _gpu_winner(self, laptop_a: Laptop, laptop_b: Laptop) -> str | None:
        score_a = self._gpu_score(laptop_a.gpu)
        score_b = self._gpu_score(laptop_b.gpu)
        if score_a > score_b:
            return "a"
        if score_b > score_a:
            return "b"
        return None

    def _gpu_score(self, gpu: str) -> int:
        if "4070" in gpu:
            return 4
        if "4060" in gpu:
            return 3
        if "4050" in gpu:
            return 2
        if "M2" in gpu:
            return 1
        return 0

    def _ram_winner(self, laptop_a: Laptop, laptop_b: Laptop) -> str | None:
        ram_a = int("".join(ch for ch in laptop_a.ram if ch.isdigit()) or "0")
        ram_b = int("".join(ch for ch in laptop_b.ram if ch.isdigit()) or "0")
        if ram_a > ram_b:
            return "a"
        if ram_b > ram_a:
            return "b"
        return None

    def _ssd_winner(self, laptop_a: Laptop, laptop_b: Laptop) -> str | None:
        size_a = 1000 if "1TB" in laptop_a.ssd.upper() else int(
            "".join(ch for ch in laptop_a.ssd if ch.isdigit()) or "0"
        )
        size_b = 1000 if "1TB" in laptop_b.ssd.upper() else int(
            "".join(ch for ch in laptop_b.ssd if ch.isdigit()) or "0"
        )
        if size_a > size_b:
            return "a"
        if size_b > size_a:
            return "b"
        return None
