from django.urls import path
from .views import home_page, redirect_viwe

urlpatterns = [
    path('', home_page, name='home_page'),
    path('<str:short_code>/', redirect_viwe, name='redirect_viwe'),
]