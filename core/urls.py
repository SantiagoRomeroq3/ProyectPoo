from django.urls import path
from core import views
 
app_name='core' # define un espacio de nombre para la aplicacion
urlpatterns = [
   #path('', views.home,name='home'),
   path('', views.HomeTemplateView.as_view(),name='home'),
   path('api/home-data/', views.home_data, name='home_data'),
   path('supplier_list/', views.SupplierListView.as_view(),name='supplier_list'),
   path('supplier_create/', views.SupplierCreateView.as_view(),name='supplier_create'),
   path('supplier_update/<int:pk>/', views.SupplierUpdateView.as_view(),name='supplier_update'),
   path('supplier_delete/<int:pk>/', views.SupplierDeleteView.as_view(),name='supplier_delete'),
   path('supplier_detail/<int:pk>/', views.SupplierDetailView.as_view(),name='supplier_detail'),
   path('customer_list/', views.CustomerListView.as_view(), name='customer_list'),
   path('customer_create/', views.CustomerCreateView.as_view(), name='customer_create'),
   path('customer_update/<int:pk>/', views.CustomerUpdateView.as_view(), name='customer_update'),
   path('customer_delete/<int:pk>/', views.CustomerDeleteView.as_view(), name='customer_delete'),
   path('customer_detail/<int:pk>/', views.CustomerDetailView.as_view(),name='customer_detail'),
]