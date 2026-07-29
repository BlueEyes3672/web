"""Recommendation page routes — HTML only."""

from flask import Blueprint, render_template

recommendation_bp = Blueprint("recommendation", __name__)


@recommendation_bp.get("/")
def index():
    """Show the recommendation form home page."""
    return render_template("index.html")


@recommendation_bp.get("/result")
def result():
    """Result shell — data loaded by JS from sessionStorage / API."""
    return render_template("result.html")
