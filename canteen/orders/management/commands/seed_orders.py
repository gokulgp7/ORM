"""Insert the five sample canteen orders from the exercise sheet."""

from django.core.management.base import BaseCommand

from canteen.orders.models import FoodOrder

ORDERS = [
    # customer_name, food_item, quantity, price, is_delivered
    ("Arun", "Pizza", 2, 250, True),
    ("Priya", "Burger", 1, 120, False),
    ("Karthik", "Sandwich", 3, 180, True),
    ("Divya", "Pizza", 1, 125, False),
    ("Sanjay", "French Fries", 2, 160, False),
]


class Command(BaseCommand):
    help = "Insert the five sample food orders (safe to run more than once)."

    def handle(self, *args, **options):
        created = 0
        for customer_name, food_item, quantity, price, is_delivered in ORDERS:
            _, was_created = FoodOrder.objects.get_or_create(
                customer_name=customer_name,
                food_item=food_item,
                defaults={
                    "quantity": quantity,
                    "price": price,
                    "is_delivered": is_delivered,
                },
            )
            created += was_created

        if created:
            self.stdout.write(self.style.SUCCESS(f"Inserted {created} food order(s)."))
        else:
            self.stdout.write("All sample orders already exist - nothing to insert.")

        self.stdout.write(f"Total orders in database: {FoodOrder.objects.count()}")
