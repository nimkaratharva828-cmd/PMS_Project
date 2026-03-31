from django.contrib import admin
from django.urls import path
from product_app.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('index/', home_view,name="home"),
    path('display/',get_All_Products,name="products"),
    path('insert_one/',insert_product,name="insert_product")
    
]
