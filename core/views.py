from django.shortcuts import render
from django.http import JsonResponse
from django.views.generic import ListView,CreateView,UpdateView, DeleteView, TemplateView, DetailView
from django.contrib.auth.mixins import LoginRequiredMixin
from core.forms import SupplierForm, CustomerForm 
from core.mixins import SupplierBaseMixin, TitleContextMixin
from .models import Supplier, Customer
from django.shortcuts import redirect, render
from django.db.models import Q
from django.urls import reverse_lazy


def home(request):
    data = {
        "title1":"Autor | TeacherCode",
        "title2":"Super Mercado Economico"
    }
   
    return render(request,'home.html',data)

class HomeTemplateView(TitleContextMixin,TemplateView):
   
    template_name = 'home.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Añadir contadores y últimos registros para mostrar en la pantalla principal
        context['supplier_count'] = Supplier.objects.count()
        context['customer_count'] = Customer.objects.count()
        # últimos 5 proveedores y clientes
        context['recent_suppliers'] = list(Supplier.objects.all().order_by('-id')[:5].values('id','name','ruc'))
        context['recent_customers'] = list(Customer.objects.all().order_by('-id')[:5].values('id','first_name','last_name','dni'))
        return context
    
    # def get_context_data(self, **kwargs):
    #     context = super().get_context_data(**kwargs)
    #     #context["suppliers"] = Supplier.objects.count()
    #     return context
    

    #return render(request,'home.html',data)

class SupplierListView(LoginRequiredMixin,TitleContextMixin,ListView): 
    model = Supplier 
    template_name = 'supplier/list.html'  # Nombre del template a usar 
    context_object_name = 'suppliers'     # Nombre del contexto a pasar al template 
    paginate_by = 10   
    title1 = None
    title2 = None                 
    title1 = "Autor | TeacherCode"
    title2 = "Listado de Proveedores mixings"

    def get_queryset(self):
        # Se Puede personalizar el queryset aquí si es necesario
        queryset = super().get_queryset()  # self.model.objects.all()
        query = self.request.GET.get('q','')
        if query:
            queryset = queryset.filter(Q(name__icontains=query) | Q(ruc__icontains=query))
        return queryset
    
   
class SupplierCreateView(LoginRequiredMixin, TitleContextMixin, SupplierBaseMixin, CreateView):
    success_url = reverse_lazy("core:supplier_list")
    title1 = '"Proveedores"'
    title2 = 'Crear Nuevo Proveedor VBC'

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)

class SupplierUpdateView(LoginRequiredMixin, TitleContextMixin, SupplierBaseMixin, UpdateView):
    success_url = reverse_lazy("core:supplier_list")
    title1 = '"Proveedores"'
    title2 = 'Editar Proveedor'

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)

class SupplierDeleteView(LoginRequiredMixin,TitleContextMixin,DeleteView):
    model = Supplier
    template_name = "supplier/delete.html"
    success_url = reverse_lazy("core:supplier_list") 
    title1 = "Eliminar"
    title2 = 'Eliminar Proveedor VBC'   
    
class SupplierDetailView(LoginRequiredMixin, TitleContextMixin, DetailView):
    model = Supplier
    template_name = "supplier/detail.html"
    context_object_name = "supplier"  # nombre del objeto en el template
    title1 = "Proveedores"
    title2 = "Datos del Proveedor"
    success_url = reverse_lazy("core:supplier_list")

class CustomerListView(LoginRequiredMixin,TitleContextMixin,ListView):
    model = Customer 
    template_name = 'customer/list.html'   
    context_object_name = 'customers'     
    paginate_by = 10   
    title1 = "Clientes"
    title2 = "Listado de Clientes VBC"
    def get_queryset(self):
        queryset = super().get_queryset()  
        query = self.request.GET.get(('q').upper,'')
        if query:
            queryset = queryset.filter(Q(first_name__icontains=query) | Q(last_name__icontains=query) | Q(dni__icontains=query))
        return queryset
    
class CustomerCreateView(LoginRequiredMixin, TitleContextMixin, CreateView):
    model = Customer
    form_class = CustomerForm
    template_name = "customer/form.html"
    success_url = reverse_lazy("core:customer_list")
    title1 = "Clientes"
    title2 = "Crear Nuevo Cliente VBC"

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)

class CustomerUpdateView(LoginRequiredMixin, TitleContextMixin, UpdateView):
    model = Customer
    form_class = CustomerForm  
    template_name = "customer/form.html"
    success_url = reverse_lazy("core:customer_list")
    title1 = "Clientes"
    title2 = "Editar Cliente VBC"

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)
    
class CustomerDeleteView(LoginRequiredMixin,TitleContextMixin,DeleteView):
    model = Customer
    template_name = "customer/delete.html"
    success_url = reverse_lazy("core:customer_list") 
    title1 = "Eliminar"
    title2 = 'Eliminar Cliente VBC'

class CustomerDetailView(LoginRequiredMixin, TitleContextMixin, DetailView):
    model = Customer
    template_name = "customer/detail.html"
    context_object_name = "customer"  # nombre del objeto en el template
    title1 = "Clientes"
    title2 = "Datos del cliente"
    success_url = reverse_lazy("core:customer_list")


def home_data(request):
    """
    Endpoint JSON para proporcionar datos de la pantalla principal
    (contadores y últimos registros). Usado por JavaScript para refrescar.
    """
    suppliers = list(Supplier.objects.all().order_by('-id')[:10].values('id','name','ruc'))
    customers = list(Customer.objects.all().order_by('-id')[:10].values('id','first_name','last_name','dni'))
    data = {
        'supplier_count': Supplier.objects.count(),
        'customer_count': Customer.objects.count(),
        'recent_suppliers': suppliers,
        'recent_customers': customers,
    }
    return JsonResponse(data)