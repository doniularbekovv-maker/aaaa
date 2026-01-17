from django.urls import path, include
from rest_framework import routers
from .views import (
    UserProfileViewSet, CategoryViewSet,
    SubCategoryViewSet, ProductListAPIView,
    ProductDetailAPIView, ProductImageViewSet,
    ReviewViewSet, CartViewSet, CartItemViewSet
)

router = routers.DefaultRouter()
router.register(r'users', UserProfileViewSet)
router.register(r'category', CategoryViewSet)
router.register(r'subcategory', SubCategoryViewSet)
router.register(r'images', ProductImageViewSet)
router.register(r'review', ReviewViewSet)
router.register(r'cart', CartViewSet)
router.register(r'cart_item', CartItemViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('product/', ProductListAPIView.as_view(), name='product_list'),
    path('product/<int:pk>/', ProductDetailAPIView.as_view(), name='product_detail'),
]
