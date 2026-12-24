"""Regression checks for the ChargeFlow power allocation simulation."""

import unittest

from simulation.capacity import CAPACITY_KW, REQUEST_KW, event_orders, final_load


class CapacityTests(unittest.TestCase):
    def test_all_six_valid_orders(self):
        orders = set(event_orders())
        self.assertEqual(len(orders), 6)
        for order in orders:
            for driver in "AB":
                self.assertLess(order.index(f"read-{driver}"), order.index(f"commit-{driver}"))

    def test_earlier_reads_can_claim_the_same_capacity(self):
        loads = [final_load(order, atomic=False) for order in event_orders()]
        self.assertCountEqual(loads, [60, 60, 72, 72, 72, 72])

    def test_atomic_allocation_in_report_scenario(self):
        for order in event_orders():
            with self.subTest(order=order):
                self.assertEqual(final_load(order, atomic=True), 60)

    def test_atomic_allocation_for_each_initial_whole_kw(self):
        for used in range(CAPACITY_KW + 1):
            for order in event_orders():
                with self.subTest(initial_kw=used, order=order):
                    result = final_load(order, atomic=True, initial_kw=used)
                    self.assertEqual(result, min(used + 2 * REQUEST_KW, CAPACITY_KW))

    def test_invalid_initial_load(self):
        for used in (-1, CAPACITY_KW + 1):
            with self.assertRaises(ValueError):
                final_load(next(event_orders()), atomic=True, initial_kw=used)


if __name__ == "__main__":
    unittest.main()
