from django import forms
from core.models import Supplier, Customer

class SupplierForm(forms.ModelForm):
    class Meta:
        model=Supplier
        fields=['name','ruc','address','phone','state']

class CustomerForm(forms.ModelForm):
    class Meta:
        model = Customer
        fields = ['dni', 'first_name', 'last_name', 'address', 'gender', 'date_of_birth', 'phone', 'email', 'image']