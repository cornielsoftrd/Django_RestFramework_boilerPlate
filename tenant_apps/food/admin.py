from django.contrib import admin

# Register your models here.
from tenant_apps.food.models import Item,Employee,Menu,Combo,Order

admin.site.register(Item)
admin.site.register(Employee)
admin.site.register(Menu)
admin.site.register(Combo)
admin.site.register(Order)