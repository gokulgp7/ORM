from django.db import models


class FoodOrder(models.Model):
    """A single food order placed at the college canteen."""

    customer_name = models.CharField(max_length=100)
    food_item = models.CharField(max_length=100)
    quantity = models.IntegerField()
    price = models.IntegerField(help_text="Price of one item in rupees")
    is_delivered = models.BooleanField(default=False)

    class Meta:
        ordering = ["id"]
        verbose_name = "Food Order"
        verbose_name_plural = "Food Orders"

    def __str__(self):
        return f"{self.customer_name} - {self.food_item} x{self.quantity}"

    @property
    def total_amount(self):
        """Bill amount for this order."""
        return self.quantity * self.price
