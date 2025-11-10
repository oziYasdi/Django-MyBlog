
from django.contrib import admin
from django.urls import path,include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',include('blog.urls') ) #blog klasörü içindeki urls'den gerekli işlemlerin include edilmesi. Baştaki tek tırnağın boş olması da direkt
    # serverin adresi ike çalıştığında ekrana gelen ekranın blog olacağı için boş bıratık. 
]
