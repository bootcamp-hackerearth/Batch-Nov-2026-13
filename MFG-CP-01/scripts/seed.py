
import random
import sys
from pathlib import Path
from datetime import date, datetime, timedelta, timezone
from decimal import Decimal
from zoneinfo import ZoneInfo

# Add project root to Python path
PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from app import app
from extensions import db
from models import Item, bom_line, inventory, mps_line


# --------------------------------------------------
# 1. CONFIGURATION
# --------------------------------------------------

RANDOM_SEED = 42
TOTAL_ITEMS = 2000
MPS_HORIZON_WEEKS = 26

ITEM_DISTRIBUTION = {
    "FG": 100,
    "SA": 300,
    "COMP": 600,
    "RM": 1000,
}

random.seed(RANDOM_SEED)


# --------------------------------------------------
# 2. ITEM GENERATION
# --------------------------------------------------

def generate_item(item_id, level):
    """Generate one item with valid planning attributes."""

    make_or_buy = "buy" if level == "RM" else "make"

    lot_size_rule = random.choice(["L4L", "FOQ", "POQ"])

    foq_qty = (
        Decimal(random.choice([50, 100, 200]))
        if lot_size_rule == "FOQ"
        else None
    )

    poq_periods = (
        random.choice([2, 3, 4])
        if lot_size_rule == "POQ"
        else None
    )

    return {
        "item_id": item_id,
        "description": f"{level} Item {item_id}",
        "make_or_buy": make_or_buy,
        "lot_size_rule": lot_size_rule,
        "foq_qty": foq_qty,
        "poq_periods": poq_periods,
        "lead_time_days": random.randint(1, 30),
        "safety_stock": Decimal(random.choice([0, 10, 20, 50])),
        "moq": Decimal(random.choice([0, 10, 25, 50])),
        "unit_cost": Decimal(random.randint(10, 500)),
        "low_level_code": {
            "FG": 0,
            "SA": 1,
            "COMP": 2,
            "RM": 3,
        }[level],
    }


# --------------------------------------------------
# 3. CREATE ITEM MASTER DATA
# --------------------------------------------------

def create_items():
    items = []
    items_by_level = {}

    for level, count in ITEM_DISTRIBUTION.items():

        level_items = []

        for number in range(1, count + 1):

            item_id = f"{level}-{number:04d}"

            item_data = generate_item(item_id, level)

            items.append(Item(**item_data))
            level_items.append(item_id)

        items_by_level[level] = level_items

    return items, items_by_level


# --------------------------------------------------
# 4. CREATE BOM RELATIONSHIPS
# --------------------------------------------------

def create_bom(items_by_level, first_monday):

    bom_rows = []

    effective_from = date(2020, 1, 6)

    # FG -> SA
    subassemblies = items_by_level["SA"]

    for index, parent in enumerate(items_by_level["FG"]):

        children = subassemblies[index * 3:(index + 1) * 3]

        for child in children:

            bom_rows.append({
                "parent_item": parent,
                "child_item": child,
                "qty_per": Decimal(random.randint(1, 4)),
                "scrap_pct": Decimal("0"),
                "operation_seq": 10,
                "effective_from": effective_from,
                "effective_to": None,
            })

    # SA -> COMP
    components = items_by_level["COMP"]

    for index, parent in enumerate(subassemblies):

        children = components[index * 2:(index + 1) * 2]

        for child in children:

            bom_rows.append({
                "parent_item": parent,
                "child_item": child,
                "qty_per": Decimal(random.randint(1, 5)),
                "scrap_pct": Decimal("0"),
                "operation_seq": 20,
                "effective_from": effective_from,
                "effective_to": None,
            })

    # COMP -> RM
    raw_materials = items_by_level["RM"]

    for parent in components:

        children = random.sample(raw_materials, 2)

        for child in children:

            bom_rows.append({
                "parent_item": parent,
                "child_item": child,
                "qty_per": Decimal(random.randint(1, 3)),
                "scrap_pct": Decimal("0"),
                "operation_seq": 30,
                "effective_from": effective_from,
                "effective_to": None,
            })

    # Apply scrap to exactly 10% of original BOM lines
    scrap_count = len(bom_rows) // 10

    scrap_indexes = random.sample(
        range(len(bom_rows)),
        scrap_count
    )

    for index in scrap_indexes:

        bom_rows[index]["scrap_pct"] = Decimal(
            random.randint(1, 5)
        )

    # Create five future-effectivity BOM revisions
    revision_date = first_monday + timedelta(
        weeks=MPS_HORIZON_WEEKS
    )

    revision_indexes = random.sample(
        range(len(bom_rows)),
        5
    )

    for index in revision_indexes:

        old_line = bom_rows[index]

        # Close the previous BOM version
        old_line["effective_to"] = (
            revision_date - timedelta(days=1)
        )

        # Create the revised BOM line
        revised_line = old_line.copy()

        revised_line["effective_from"] = revision_date
        revised_line["effective_to"] = None

        revised_line["qty_per"] = (
            old_line["qty_per"] + Decimal("1")
        )

        bom_rows.append(revised_line)

    return bom_rows


# --------------------------------------------------
# 5. CREATE INVENTORY DATA
# --------------------------------------------------

def create_inventory(items_by_level):

    inventory_rows = []

    current_time = datetime.now(timezone.utc)

    for level_items in items_by_level.values():

        for item_id in level_items:

            scheduled_receipts = {}

            # Some items have scheduled future receipts
            if random.random() < 0.20:

                receipt_date = (
                    datetime.now(
                        ZoneInfo("Asia/Kolkata")
                    ).date()
                    + timedelta(days=7 * random.randint(1, 8))
                )

                scheduled_receipts[receipt_date.isoformat()] = (
                    random.randint(10, 100)
                )

            inventory_rows.append({
                "item_id": item_id,
                "on_hand": Decimal(
                    random.randint(0, 500)
                ),
                "scheduled_receipts": scheduled_receipts,
                "as_of": current_time,
            })

    return inventory_rows


# --------------------------------------------------
# 6. CREATE 26-WEEK MPS DATA
# --------------------------------------------------

def create_mps(items_by_level, first_monday):

    mps_rows = []

    for item_id in items_by_level["FG"]:

        for week_number in range(MPS_HORIZON_WEEKS):

            week_start = first_monday + timedelta(
                weeks=week_number
            )

            quantity = Decimal(
                random.randint(50, 300)
            )

            source = random.choice([
                "forecast",
                "sales order"
            ])

            mps_rows.append({
                "item_id": item_id,
                "week_start": week_start,
                "quantity": quantity,
                "source": source,
            })

    return mps_rows


# --------------------------------------------------
# 7. MAIN SEED FUNCTION
# --------------------------------------------------

def seed_database():

    with app.app_context():

        # Check whether the database already contains seed data
        item_count = db.session.query(Item).count()
        bom_count = db.session.execute(
            db.select(db.func.count()).select_from(bom_line)
        ).scalar_one()

        inventory_count = db.session.execute(
            db.select(db.func.count()).select_from(inventory)
        ).scalar_one()

        mps_count = db.session.execute(
            db.select(db.func.count()).select_from(mps_line)
        ).scalar_one()

        if item_count == TOTAL_ITEMS:
            print("Seed data already exists. Nothing inserted.")
            return

        if any([
            item_count,
            bom_count,
            inventory_count,
            mps_count
        ]):
            raise RuntimeError(
                "Database contains partial or existing data. "
                "Seed operation stopped to prevent duplicates."
            )

        print("Starting database seeding...")

        try:

            # Generate items
            items, items_by_level = create_items()

            assert len(items) == TOTAL_ITEMS

            db.session.add_all(items)
            db.session.flush()

            print("Items prepared:", len(items))

            # Find the next Monday in Asia/Kolkata
            today = datetime.now(
                ZoneInfo("Asia/Kolkata")
            ).date()

            days_until_monday = (
                7 - today.weekday()
            ) % 7

            if days_until_monday == 0:
                days_until_monday = 7

            first_monday = today + timedelta(
                days=days_until_monday
            )

            # Generate BOM
            bom_rows = create_bom(
                items_by_level,
                first_monday
            )

            db.session.execute(
                bom_line.insert(),
                bom_rows
            )

            print("BOM lines prepared:", len(bom_rows))

            # Generate inventory
            inventory_rows = create_inventory(
                items_by_level
            )

            db.session.execute(
                inventory.insert(),
                inventory_rows
            )

            print(
                "Inventory records prepared:",
                len(inventory_rows)
            )

            # Generate MPS
            mps_rows = create_mps(
                items_by_level,
                first_monday
            )

            db.session.execute(
                mps_line.insert(),
                mps_rows
            )

            print("MPS records prepared:", len(mps_rows))

            # Commit all data together
            db.session.commit()

            print("\nSeed completed successfully!")
            print("Total items:", len(items))
            print("BOM lines:", len(bom_rows))
            print("Inventory records:", len(inventory_rows))
            print("MPS records:", len(mps_rows))
            print("MPS horizon:", MPS_HORIZON_WEEKS, "weeks")
            print("First MPS week:", first_monday)

        except Exception:

            db.session.rollback()

            print("Seeding failed. Database changes rolled back.")

            raise


# --------------------------------------------------
# 8. SCRIPT ENTRY POINT
# --------------------------------------------------

if __name__ == "__main__":
    seed_database()
