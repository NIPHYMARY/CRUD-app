# from django.contrib import admin
from django.urls import path
from .views import ItemList, ItemDetail  

urlpatterns = [
    # path('admin/', admin.site.urls),
    path('items/', ItemList.as_view(), name='item_list'),
    path('items/<int:pk>/', ItemDetail.as_view(), name='item_detail'),
]
