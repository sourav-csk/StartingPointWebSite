from django.db import models


class Expense(models.Model):
    FOOD = 'food'
    TRAVEL = 'travel'
    BILLS = 'bills'
    SHOPPING = 'shopping'
    OTHER = 'other'

    CATEGORY_CHOICES = (
        (FOOD, 'Food'),
        (TRAVEL, 'Travel'),
        (BILLS, 'Bills'),
        (SHOPPING, 'Shopping'),
        (OTHER, 'Other'),
    )

    title = models.CharField(max_length=120)
    category = models.CharField(max_length=32, choices=CATEGORY_CHOICES, default=OTHER)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    spent_on = models.DateField()
    note = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-spent_on', '-created_at']

    def __str__(self):
        return '%s ($%s)' % (self.title, self.amount)
