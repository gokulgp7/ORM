"""Food Order Tracker - Django ORM demo.

Run it from the project root (the folder containing manage.py):

    python scripts/orm_practice.py

The script walks through every common ORM operation: create, read, filter,
update, aggregate and delete.  Everything runs inside one database
transaction that is rolled back at the end, so the five sample orders are
never changed by the demo.
"""

import os
import sys
from pathlib import Path

import django

# Make the project importable no matter where the script is called from.
BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "canteen.settings")
django.setup()

from django.db import transaction  # noqa: E402
from django.db.models import Avg, F, Max, Min, Sum  # noqa: E402

from canteen.orders.models import FoodOrder  # noqa: E402


def title(text):
    print(f"\n{'=' * 62}\n{text}\n{'=' * 62}")


def show(queryset):
    """Print a queryset as a small text table."""
    rows = list(queryset)
    if not rows:
        print("  (no rows)")
        return
    print(f"  {'ID':<4}{'Customer':<12}{'Food Item':<16}{'Qty':>4}{'Price':>7}{'Delivered':>11}")
    print(f"  {'-' * 54}")
    for order in rows:
        print(
            f"  {order.id:<4}{order.customer_name:<12}{order.food_item:<16}"
            f"{order.quantity:>4}{order.price:>7}{'Yes' if order.is_delivered else 'No':>11}"
        )
    print(f"  ({len(rows)} row{'s' if len(rows) != 1 else ''})")


def demo():
    title("1. CREATE - insert a new order with .create()")
    temp = FoodOrder.objects.create(
        customer_name="Rahul",
        food_item="Samosa",
        quantity=4,
        price=15,
        is_delivered=False,
    )
    print(f"  Created: {temp}  (id={temp.id})")

    title("2. READ ALL - FoodOrder.objects.all()")
    show(FoodOrder.objects.all())

    title("3. FILTER - pending orders: .filter(is_delivered=False)")
    show(FoodOrder.objects.filter(is_delivered=False))

    title("4. FILTER - orders above 150: .filter(price__gt=150)")
    show(FoodOrder.objects.filter(price__gt=150))

    title("5. FILTER - name starts with 'P': .filter(customer_name__startswith='P')")
    show(FoodOrder.objects.filter(customer_name__startswith="P"))

    title("6. EXCLUDE - every order that is NOT Pizza: .exclude(food_item='Pizza')")
    show(FoodOrder.objects.exclude(food_item="Pizza"))

    title("7. GET - one row: .get(id=1)")
    order = FoodOrder.objects.get(id=1)
    print(f"  {order.customer_name} ordered {order.food_item} x{order.quantity}")
    print(f"  Bill amount: Rs. {order.quantity * order.price}")

    title("8. VALUES / VALUES_LIST - only the columns you need")
    print("  .values('customer_name', 'food_item'):")
    for row in FoodOrder.objects.values("customer_name", "food_item"):
        print(f"    {row}")
    print("  .values_list('customer_name', flat=True):")
    print(f"    {list(FoodOrder.objects.values_list('customer_name', flat=True))}")

    title("9. ORDER BY / LIMIT - costliest first, top 3")
    show(FoodOrder.objects.order_by("-price")[:3])

    title("10. UPDATE one row - change the temp order, then save()")
    temp.quantity = 5
    temp.save()
    print(f"  After save(): {temp} -> Rs. {temp.quantity * temp.price}")

    title("11. UPDATE many rows - mark every Pizza as delivered: .update()")
    updated = FoodOrder.objects.filter(food_item="Pizza").update(is_delivered=True)
    print(f"  Rows updated: {updated}")
    show(FoodOrder.objects.filter(food_item="Pizza"))

    title("12. UPDATE with F() - raise every price by Rs. 10 in SQL")
    FoodOrder.objects.all().update(price=F("price") + 10)
    print("  All prices increased by Rs. 10")
    show(FoodOrder.objects.order_by("id"))

    title("13. AGGREGATE - Sum / Avg / Min / Max")
    stats = FoodOrder.objects.aggregate(
        total_items=Sum("quantity"),
        average_price=Avg("price"),
        cheapest=Min("price"),
        costliest=Max("price"),
    )
    for key, value in stats.items():
        print(f"  {key:<15}: {value}")

    title("14. ANNOTATE - add a computed column: quantity * price")
    for row in FoodOrder.objects.annotate(bill=F("quantity") * F("price")):
        print(f"  {row.customer_name:<10} {row.food_item:<14} Rs. {row.bill}")

    title("15. EXISTS / COUNT")
    print(f"  Any pending order? {FoodOrder.objects.filter(is_delivered=False).exists()}")
    print(f"  Total orders     : {FoodOrder.objects.count()}")

    title("16. DELETE - remove only the temporary order")
    temp_id = temp.id
    temp.delete()
    print(f"  Deleted order id={temp_id}. Remaining rows: {FoodOrder.objects.count()}")


if __name__ == "__main__":
    with transaction.atomic():
        demo()
        # Undo every change made above so the sample data stays exactly as
        # it was inserted by `python manage.py seed_orders`.
        transaction.set_rollback(True)

    title("Done")
    print("  All changes were rolled back - the database still holds the 5 sample orders.")
    print("  Open http://127.0.0.1:8000/ or run `python manage.py shell` to explore further.")
