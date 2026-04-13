from django.db.models import Sum
from django.shortcuts import redirect, render

from .forms import ExpenseForm
from .models import Expense


def dashboard(request):
    form = ExpenseForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('expenses:dashboard')

    expenses = Expense.objects.all()
    total_spent = expenses.aggregate(total=Sum('amount'))['total'] or 0

    by_category = []
    category_totals = expenses.values('category').annotate(total=Sum('amount')).order_by('-total')
    label_lookup = dict(Expense.CATEGORY_CHOICES)
    for row in category_totals:
        by_category.append({
            'category': label_lookup.get(row['category'], row['category']),
            'total': row['total'],
        })

    context = {
        'form': form,
        'expenses': expenses[:10],
        'total_spent': total_spent,
        'by_category': by_category,
    }
    return render(request, 'expenses/dashboard.html', context)
