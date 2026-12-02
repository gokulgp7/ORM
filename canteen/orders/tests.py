from django.test import TestCase

from .models import FoodOrder


class FoodOrderModelTests(TestCase):
    def test_total_amount(self):
        order = FoodOrder(customer_name="Arun", food_item="Pizza", quantity=2, price=250)
        self.assertEqual(order.total_amount, 500)

    def test_str(self):
        order = FoodOrder(customer_name="Arun", food_item="Pizza", quantity=2, price=250)
        self.assertEqual(str(order), "Arun - Pizza x2")

    def test_default_is_not_delivered(self):
        order = FoodOrder.objects.create(
            customer_name="Test", food_item="Tea", quantity=1, price=10
        )
        self.assertFalse(order.is_delivered)

    def test_filter_pending_orders(self):
        FoodOrder.objects.create(
            customer_name="A", food_item="Pizza", quantity=1, price=100, is_delivered=True
        )
        FoodOrder.objects.create(
            customer_name="B", food_item="Burger", quantity=1, price=50, is_delivered=False
        )
        self.assertEqual(FoodOrder.objects.filter(is_delivered=False).count(), 1)
