"""REST API routes — thin Controller, one Model entry per action."""

from __future__ import annotations

from flask import Blueprint, jsonify, request

from constants import FORM_FIELDS
from models.database import Database
from models.inference import InferenceEngine

api_bp = Blueprint("api", __name__, url_prefix="/api")


def _ok(data: dict, status: int = 200):
    return jsonify({"success": True, "data": data}), status


def _fail(message: str, status: int = 400):
    return jsonify({"success": False, "error": message}), status


@api_bp.get("/health")
def health():
    """Ping app and MySQL via Database.ping()."""
    database_ok = Database().ping()
    if not database_ok:
        return jsonify(
            {"success": False, "error": "Database unavailable", "data": {"status": "error", "database": "down"}}
        ), 503
    return _ok({"status": "ok", "database": "ok"})


@api_bp.get("/laptops")
def list_laptops():
    """List catalog from MySQL."""
    laptops = Database().get_all_laptops()
    return _ok({"laptops": [item.to_dict() for item in laptops]})


@api_bp.post("/recommend")
def recommend():
    """Validate JSON shape, then InferenceEngine.run (only Model entry)."""
    payload, error = _read_json()
    if error:
        return _fail(error)

    facts, error = _validate_recommend(payload)
    if error:
        return _fail(error)

    result = InferenceEngine().run(facts)
    return _ok(result)


@api_bp.post("/compare")
def compare():
    """Validate ids, then Database.compare_laptops (only Model entry)."""
    payload, error = _read_json()
    if error:
        return _fail(error)

    id_a = str(payload.get("laptop_a") or "").strip()
    id_b = str(payload.get("laptop_b") or "").strip()
    if not id_a or not id_b:
        return _fail("Missing laptop_a or laptop_b")

    table = Database().compare_laptops(id_a, id_b)
    if table.get("error"):
        return _fail(table["error"])
    return _ok(table)


def _read_json() -> tuple[dict | None, str | None]:
    if not request.is_json:
        return None, "Content-Type must be application/json"
    payload = request.get_json(silent=True)
    if not isinstance(payload, dict):
        return None, "Invalid JSON body"
    return payload, None


def _validate_recommend(payload: dict) -> tuple[dict[str, str] | None, str | None]:
    facts = {field: str(payload.get(field) or "").strip() for field in FORM_FIELDS}
    if not facts.get("purpose") or not facts.get("budget"):
        return None, "Missing purpose or budget"
    return facts, None
