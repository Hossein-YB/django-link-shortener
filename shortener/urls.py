from django.urls import path
from .views import home_page, redirect_view

urlpatterns = [
    path('', home_page, name='home_page'),
    path('<str:short_code>/', redirect_view, name='redirect_view'),
]