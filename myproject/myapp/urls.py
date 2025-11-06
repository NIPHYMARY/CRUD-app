from django.urls import path
from . import views

urlpatterns = [
    path('itemlist/', views.item_list, name='itemlist'),
    path('create/', views.item_create, name='itemcreate'),
    path('update/<int:pk>/', views.item_update, name='itemupdate'),
    path('delete/<int:pk>/', views.item_delete, name='itemdelete'),
]
