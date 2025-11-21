# menu/views.py

from django.shortcuts import render
from .models import MenuItem   # ← اطمینان از import درست مدل

def menu_view(request):
    from .models import Category
    categories = Category.objects.prefetch_related('items').all()
    return render(request, 'menu/menu.html', {'categories': categories})