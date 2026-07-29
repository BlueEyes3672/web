"""Comparison page routes — HTML only."""

from flask import Blueprint, render_template

comparison_bp = Blueprint("comparison", __name__)


@comparison_bp.get("/compare")
def compare():
    """Compare shell — options and table loaded via API."""
    return render_template("compare.html")
