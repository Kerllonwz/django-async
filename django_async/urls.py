from django.contrib import admin
from django.urls import path
from core.views import async_home

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', async_home, name='home'),
]
