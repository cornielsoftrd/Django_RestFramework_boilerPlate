from django.contrib import admin
from django.urls import path
from core import urls

urlpatterns = [
    path('publicadmin/', admin.site.urls),
    #path('products', ProductViewSet.as_view()),

]
