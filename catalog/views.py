from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin, UserPassesTestMixin
from django.core.exceptions import PermissionDenied
from django.shortcuts import render

from .forms import ProductModeratorForm
from .models import Product, Contact, Category
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from catalog.forms import ProductForm, ContactForm
from  django.core.cache import cache

from .services import get_products_by_category


class OwnerOrModeratorRequiredMixin(UserPassesTestMixin):
    def test_func(self):
        product = self.get_object()
        user = self.request.user
        is_owner = product.owner == user
        is_moderator = user.is_staff
        return is_owner or is_moderator

    def handle_no_permission(self):

        raise PermissionDenied("У вас нет прав для выполнения этого действия.")


class ProductsListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = Product
    template_name = 'catalog/product_list.html'
    context_object_name = 'products'
    permission_required = 'catalog.view_product'



def products_by_category_view(request, category_id):
    products = get_products_by_category(category_id)
    return render(request, 'product_list_by_category.html', {'products': products})


class ProductDetailView(PermissionRequiredMixin, LoginRequiredMixin, DetailView):
    model = Product
    permission_required = 'catalog.view_product'

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)


class ProductCreateView(PermissionRequiredMixin, LoginRequiredMixin, CreateView):
    model = Product
    form_class = ProductForm
    success_url = reverse_lazy('catalog:product_list')
    permission_required = 'catalog.add_product'

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)

    def unpublish_product(self):
        user = self.request.user
        if user == self.object.owner:
            return ProductForm
        if user.has_perm('product.can_unpublish_product') and user.has_perm('product.delete_product'):
            return ProductModeratorForm
        raise PermissionDenied


class ProductUpdateView( LoginRequiredMixin, UpdateView):
    model = Product
    form_class = ProductForm
    success_url = reverse_lazy('catalog:product_list')
    permission_required = 'catalog.change_product'

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)


class ProductDeleteView(OwnerOrModeratorRequiredMixin, PermissionRequiredMixin, LoginRequiredMixin, DeleteView):
    model = Product
    success_url = reverse_lazy('catalog:product_list')
    permission_required = 'catalog.delete_product'


class ContactListView(ListView):
    model = Contact
    form_class = ContactForm
    context_object_name = 'contacts'


class CategoryListView(ListView):
    model = Category
    template_name = 'catalog:product_list'
    context_object_name = 'categories'
    def get_queryset(self):
        queryset = cache.get('authors_queryset')
        if not queryset:
            queryset = super().get_queryset()
            cache.set('category_queryset', queryset, 60 * 15)
        return queryset



