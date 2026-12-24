from flask import Blueprint, render_template

pages_bp = Blueprint("pages", __name__)


@pages_bp.route("/")
def home():
    return render_template("index.html")


@pages_bp.route("/items")
def items_page():
    return render_template("items.html")


@pages_bp.route("/bom")
def bom_page():
    return render_template("bom.html")


@pages_bp.route("/mps")
def mps_page():
    return render_template("mps.html")


@pages_bp.route("/mrp")
def mrp_page():
    return render_template("mrp_run.html")