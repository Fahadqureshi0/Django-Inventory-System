from django.urls import path
from .import views


urlpatterns = [
    path('', views.home_view, name="home"),
    path('create/', views.product_view, name="product"),
    path('list/', views.read_products, name="read_products"),
    path('update/<int:product_id>/', views.product_update, name="update_product"),
    path('delete/<int:product_id>/', views.product_delete, name="delete_products"),
]