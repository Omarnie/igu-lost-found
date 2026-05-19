from django.urls import path
from . import views

urlpatterns = [
    path('', views.item_list, name='item_list'),
    path('add/', views.add_item, name='add_item'),
    path('<int:pk>/', views.item_detail, name='item_detail'),
    path('item/<int:pk>/delete/', views.delete_item, name='delete_item'),
    path('contact/', views.contact, name='contact'),
]