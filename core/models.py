from django.db import models
from django.contrib.auth.models import User

class Supplier(models.Model):
    name = models.CharField(max_length=100)
    ruc = models.CharField(max_length=13)
    address = models.CharField(max_length=200)
    phone = models.CharField(max_length=20)
    user = models.ForeignKey(User,on_delete=models.PROTECT)
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
    state = models.BooleanField('Activo', default = True)

    class Meta:
        verbose_name = 'Proveedor'
        verbose_name_plural = 'Proveedores'
      
    def __str__(self):
        return f"{self.name} - {self.ruc}"
    
class Customer(models.Model): 
    dni = models.CharField(verbose_name='Dni',max_length=13, unique=True, blank=True, null=True)
    first_name = models.CharField(verbose_name='Nombres',max_length=50)
    last_name = models.CharField(verbose_name='Apellidos',max_length=50)
    address = models.TextField(verbose_name='Dirección',blank=True, null=True)
    gender = models.CharField(verbose_name='Sexo',max_length=1, choices=(('M','Masculino'),('F','Femenino')), default='M')
    date_of_birth = models.DateField(verbose_name='Fecha Nacimiento',blank=True, null=True)
    phone = models.CharField(verbose_name='Telefono',max_length=50, blank=True, null=True)
    email = models.CharField(verbose_name='Correo',max_length=100, blank=True, null=True)
    image = models.ImageField(verbose_name='Foto',upload_to='customers/',blank=True,null=True,default='products/default.png')
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
    state = models.BooleanField(verbose_name='Activo', default = True)
 
    class Meta:
        verbose_name = "Cliente"
        verbose_name_plural = "Clientes"
        ordering = ['last_name']
        indexes = [models.Index(fields=['last_name']),]

    def save(self, *args, **kwargs):
        if self.first_name:
            self.first_name = self.first_name.upper()
        if self.last_name:
            self.last_name = self.last_name.upper()
        super(Customer, self).save(*args, **kwargs)
    
    @property
    def get_full_name(self):
        return f"{self.last_name} {self.first_name}"
    
    def __str__(self):
        return f"{self.last_name} {self.first_name}"