from django.contrib import admin
from django.urls import path, include
from alumnos import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.inicio_CAVM, name='inicio'),
    path('alumnos/', include('alumnos.urls')),
]
