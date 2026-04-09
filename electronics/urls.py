from django.urls import path
from . import views

app_name = 'electronics'

urlpatterns = [
    path('', views.index, name='index'),
    path('catalog/', views.ProductListView.as_view(), name='product_list'),
    path('catalog/<slug:category_slug>/', views.ProductListView.as_view(), name='product_list_by_category'),
    path('product/create/', views.ProductCreateView.as_view(), name='product_create'),  # 👈 ПЕРЕД detail
    path('product/<slug:slug>/', views.ProductDetailView.as_view(), name='product_detail'),
    path('product/<slug:slug>/update/', views.ProductUpdateView.as_view(), name='product_update'),
    path('product/<slug:slug>/delete/', views.ProductDeleteView.as_view(), name='product_delete'),
]