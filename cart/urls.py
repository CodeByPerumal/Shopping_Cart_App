from django.urls import path
from cart import views

urlpatterns = [
    path('', views.home_view, name='home'),
    path('add/', views.add_item_view, name='add_item'),
    path('display/', views.display_items_view, name='display_items'),
]
