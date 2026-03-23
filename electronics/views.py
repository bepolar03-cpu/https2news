from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from .models import Product, Category, Brand
from .forms import ProductForm

# Главная страница
def index(request):
    categories = Category.objects.all()
    new_products = Product.objects.filter(available=True)[:8]
    context = {
        'categories': categories,
        'new_products': new_products,
    }
    return render(request, 'electronics/index.html', context)

# Список товаров
class ProductListView(ListView):
    model = Product
    template_name = 'electronics/product_list.html'
    context_object_name = 'products'
    paginate_by = 12

    def get_queryset(self):
        queryset = Product.objects.filter(available=True)
        category_slug = self.kwargs.get('category_slug')
        if category_slug:
            category = get_object_or_404(Category, slug=category_slug)
            queryset = queryset.filter(category=category)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = Category.objects.all()
        context['brands'] = Brand.objects.all()
        return context

# Детальная страница товара
class ProductDetailView(DetailView):
    model = Product
    template_name = 'electronics/product_detail.html'
    context_object_name = 'product'

# Создание товара
class ProductCreateView(CreateView):
    model = Product
    form_class = ProductForm
    template_name = 'electronics/product_form.html'
    success_url = reverse_lazy('electronics:product_list')

# Редактирование товара
class ProductUpdateView(UpdateView):
    model = Product
    form_class = ProductForm
    template_name = 'electronics/product_form.html'
    success_url = reverse_lazy('electronics:product_list')

# Удаление товара
class ProductDeleteView(DeleteView):
    model = Product
    template_name = 'electronics/product_confirm_delete.html'
    success_url = reverse_lazy('electronics:product_list')