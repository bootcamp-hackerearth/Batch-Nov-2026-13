
from flask import Blueprint, render_template

from app.models.item import Item
from app.models.bom_line import BOMLine
from app.models.mps_line import MPSLine
from app.models.inventory import Inventory

pages_bp = Blueprint("pages", __name__)


# Dashboard
@pages_bp.route("/material-requirements-planning")
@pages_bp.route("/")
def dashboard():
    total_items = Item.query.count()
    total_bom_lines = BOMLine.query.count()
    total_mps_lines = MPSLine.query.count()
    total_inventory_records = Inventory.query.count()

    inventory_coverage = (
        round((total_inventory_records / total_items) * 100, 1)
        if total_items > 0 else 0
    )

    return render_template(
        "dashboard.html",
        total_items=total_items,
        total_bom_lines=total_bom_lines,
        total_mps_lines=total_mps_lines,
        total_inventory_records=total_inventory_records,
        inventory_coverage=inventory_coverage
    )


# Items
@pages_bp.route("/material-requirements-planning/items")
@pages_bp.route("/items")
def items_page():
    return render_template("items.html")


# BOM
@pages_bp.route("/material-requirements-planning/bom")
@pages_bp.route("/bom")
def bom_page():
    return render_template("bom.html")


# MPS
@pages_bp.route("/material-requirements-planning/mps")
@pages_bp.route("/mps")
def mps_page():
    return render_template("mps.html")


# MRP Run
@pages_bp.route("/material-requirements-planning/mrp/run")
@pages_bp.route("/mrp/run")
def mrp_run_page():
    return render_template("mrp_run.html")
