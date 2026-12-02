from django.db.models import Count, F, Sum
from django.shortcuts import get_object_or_404, redirect, render

from .models import FoodOrder


def order_list(request):
    """Show every order stored in the database, plus a few ORM statistics."""
    # Toggle delivery status straight from the table (Bonus: an ORM .save()).
    if request.method == "POST":
        order = get_object_or_404(FoodOrder, pk=request.POST.get("order_id"))
        order.is_delivered = not order.is_delivered
        order.save(update_fields=["is_delivered"])
        return redirect("orders:order_list")

    orders = FoodOrder.objects.all()

    totals = FoodOrder.objects.aggregate(
        total_orders=Count("id"),
        total_revenue=Sum(F("quantity") * F("price")),
    )

    context = {
        "orders": orders,
        "total_orders": totals["total_orders"] or 0,
        "total_revenue": totals["total_revenue"] or 0,
        "delivered_count": orders.filter(is_delivered=True).count(),
        "pending_count": orders.filter(is_delivered=False).count(),
    }
    return render(request, "orders/order_list.html", context)
