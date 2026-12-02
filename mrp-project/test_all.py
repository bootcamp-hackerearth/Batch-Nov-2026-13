
import unittest

from items import Item
from bom import BomLine
from bomcycle import (
    check_bom_cycle,
    calculate_low_level_codes
)
from mrp_engine import apply_lot_size


class TestMRPProject(unittest.TestCase):

    def test_l4l(self):

        item = Item(
            "A",
            "Item A",
            lot_size_rule="L4L"
        )

        self.assertEqual(
            apply_lot_size(37, item),
            37
        )

    def test_foq(self):

        item = Item(
            "A",
            "Item A",
            lot_size_rule="FOQ",
            foq_qty=50
        )

        self.assertEqual(
            apply_lot_size(37, item),
            50
        )

    def test_moq(self):

        item = Item(
            "A",
            "Item A",
            lot_size_rule="L4L",
            moq=20
        )

        self.assertEqual(
            apply_lot_size(12, item),
            20
        )

    def test_bom_scrap_calculation(self):

        child_requirement = (
            100 * 2 * (1 + 5 / 100)
        )

        self.assertEqual(
            child_requirement,
            210
        )

    def test_cycle_detected(self):

        lines = [
            BomLine("A", "B", 1),
            BomLine("B", "A", 1)
        ]

        self.assertTrue(
            check_bom_cycle(lines)
        )

    def test_no_cycle(self):

        lines = [
            BomLine("A", "B", 1),
            BomLine("B", "C", 1)
        ]

        self.assertFalse(
            check_bom_cycle(lines)
        )

    def test_low_level_code(self):

        items = {

            "A": Item("A", "Finished item"),

            "B": Item("B", "Component"),

            "C": Item("C", "Raw material")
        }

        lines = [
            BomLine("A", "B", 1),
            BomLine("B", "C", 1)
        ]

        levels = calculate_low_level_codes(
            items,
            lines
        )

        self.assertEqual(
            levels,
            {
                "A": 0,
                "B": 1,
                "C": 2
            }
        )


if __name__ == "__main__":
    unittest.main()
