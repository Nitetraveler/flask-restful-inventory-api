from flask import Blueprint

views_bp = Blueprint("views", __name__)


@views_bp.get("/report")
def report():
    return "Report coming soon\n"
