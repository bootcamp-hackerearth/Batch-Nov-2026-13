from flask import Blueprint, render_template

from app.models import Item, BOMLine, MPSLine, Inventory

pages_bp = Blueprint("pages", __name__)


# Home Dashboard
@pages_bp.route("/")
def home():

    # Get total records from database tables
    total_items = Item.query.count()

    total_bom_components = BOMLine.query.count()

    total_mps_records = MPSLine.query.count()

    total_inventory_records = Inventory.query.count()

    # Get Item Status Counts
    make_items = Item.query.filter_by(
        make_or_buy="MAKE"
    ).count()

    buy_items = Item.query.filter_by(
        make_or_buy="BUY"
    ).count()

    # Get Inventory Status
    zero_stock_items = Inventory.query.filter(
        Inventory.on_hand <= 0
    ).count()

    # Prepare Dashboard Data
    dashboard_stats = {
        "total_items": total_items,
        "total_bom_components": total_bom_components,
        "total_mps_records": total_mps_records,
        "total_inventory_records": total_inventory_records,
        "make_items": make_items,
        "buy_items": buy_items,
        "zero_stock_items": zero_stock_items
    }

    return render_template(
        "index.html",
        stats=dashboard_stats
    )


# Items Page
@pages_bp.route("/items")
def items_page():
    return render_template("items.html")


# BOM Page
@pages_bp.route("/bom")
def bom_page():
    return render_template("bom.html")


# MPS Page
@pages_bp.route("/mps")
def mps_page():
    return render_template("mps.html")


# MRP Page
@pages_bp.route("/mrp")
def mrp_page():
    return render_template("mrp_run.html")