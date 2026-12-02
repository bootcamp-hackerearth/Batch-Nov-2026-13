
from datetime import date, timedelta

from items import Item, ItemMaster
from bom import BomLine
from bomcycle import calculate_low_level_codes
from mps_inventary import MPSLine, Inventory
from mrp_engine import MRPEngine


def monday_of_current_week():

    today = date.today()

    return today - timedelta(days=today.weekday())


def main():

    # 1. Create items
    master = ItemMaster()

    master.add_item(
        Item(
            "FG-100",
            "Finished Product",
            "MAKE",
            "L4L",
            lead_time_days=7
        )
    )

    master.add_item(
        Item(
            "RM-200",
            "Raw Material",
            "BUY",
            "FOQ",
            foq_qty=50,
            lead_time_days=14,
            safety_stock=10
        )
    )

    # 2. Create BOM
    bom_lines = [
        BomLine(
            "FG-100",
            "RM-200",
            qty_per=2,
            scrap_pct=5
        )
    ]

    # 3. Check BOM and calculate levels
    calculate_low_level_codes(
        master.items,
        bom_lines
    )

    # 4. Create production schedule
    start_week = monday_of_current_week()

    mps = [
        MPSLine("FG-100", start_week, 100),

        MPSLine(
            "FG-100",
            start_week + timedelta(weeks=1),
            150
        )
    ]

    # 5. Add inventory
    inventory = {

        "FG-100": Inventory(
            "FG-100",
            on_hand=0
        ),

        "RM-200": Inventory(
            "RM-200",
            on_hand=20
        )
    }

    # 6. Run MRP engine
    engine = MRPEngine(
        master.items,
        bom_lines,
        mps,
        inventory
    )

    engine.run(
        start_week,
        horizon_weeks=4
    )

    # 7. Display results
    engine.print_report()


if __name__ == "__main__":
    main()
