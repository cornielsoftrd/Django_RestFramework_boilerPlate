from django.contrib import admin
from django.urls import path, include
from rest_framework.documentation import include_docs_urls
from rest_framework.routers import DefaultRouter
from .views import (
    EmployeeViewSet, MenuViewSet, ItemViewSet,
    ComboViewSet, OrderViewSet, PaymentMethodViewSet
)

router = DefaultRouter()
router.register(r'employees', EmployeeViewSet)
router.register(r'menus', MenuViewSet)
router.register(r'items', ItemViewSet)
router.register(r'combos', ComboViewSet)
router.register(r'orders', OrderViewSet)
router.register(r'payment-methods', PaymentMethodViewSet)

urlpatterns = [
    path('tenantadmin/', admin.site.urls),
    path('', include(router.urls)),
     

]
