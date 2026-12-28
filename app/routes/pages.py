from flask import Blueprint, render_template
from app.models.item import Item
from app.models.bom_line import BOMLine
from app.models.mps_line import MPSLine
from app.models.inventory import Inventory


pages_bp = Blueprint("pages", __name__)


@pages_bp.route("/")
def index():
    counts = {
        "items": Item.query.count(),
        "bom": BOMLine.query.count(),
        "mps": MPSLine.query.count(),
        "inventory": Inventory.query.count()
    }

    return render_template(
        "index.html",
        counts=counts
    )


@pages_bp.route("/mrp")
def mrp():
    return render_template("mrp.html")