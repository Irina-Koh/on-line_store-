from django.urls import path
from catalog.apps import NewappConfig
from django.views.decorators.cache import cache_page

from . import views
from .views import ProductsListView, ProductDetailView, ProductCreateView, ProductUpdateView, ProductDeleteView, \
    ContactListView, products_by_category_view

app_name = NewappConfig.name

urlpatterns = [
    path('', ProductsListView.as_view(), name='product_list'),
    path('products/<int:pk>/', cache_page(60)(ProductDetailView.as_view()), name='product_detail'),
    path('products/create/', ProductCreateView.as_view(), name='product_create'),
    path('products/<int:pk>/update/', ProductUpdateView.as_view(), name='product_update'),
    path('products/<int:pk>/delete/', ProductDeleteView.as_view(), name='product_delete'),
    path('products/contacts/', ContactListView.as_view(), name='product_contacts'),
    path('category/<int:category_id>/', products_by_category_view, name='product_list_by_category'),
]
