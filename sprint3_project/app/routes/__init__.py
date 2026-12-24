
from flask import Blueprint, render_template

pages_bp = Blueprint("pages", __name__)


@pages_bp.route("/")
def dashboard():
    return render_template("base.html")

@pages_bp.route("/mrp/run")
def mrp_run_page():
    return render_template("mrp_run.html")