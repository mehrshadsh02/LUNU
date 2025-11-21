# menu/urls.py

from django.urls import path
from . import views   # ویوهای همین اپ menu

urlpatterns = [
    path('', views.menu_view, name='menu'),   # صفحه‌ی اصلی منو
]
