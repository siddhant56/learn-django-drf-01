from django.urls import path
from . import views

urlpatterns = [
    path('products/', views.ProductListCreateAPIView.as_view(), name='product-list'),
    path('products/info/', views.ProductInfoAPIView.as_view(), name='product-info'),
    path('orders/', views.OrderListAPIView.as_view(), name='order-list'),
    path('users/orders/', views.UserOrderListAPIView.as_view(), name='user-order-list'),
    path('products/<int:pk>/', views.ProductDetailAPIView.as_view(), name='product-detail')
]
