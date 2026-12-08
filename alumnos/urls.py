from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.alumno_list, name='alumno_list'),
    path('nuevo/', views.create_alumno, name='create_alumno'),
    path('editar/<int:pk>/', views.update_alumno, name='update_alumno'),
    path('eliminar/<int:pk>/', views.delete_alumno, name='delete_alumno'),
    path('pdf/', views.generar_pdf_alumno, name='generar_pdf_alumno'),

    # rutas para login
    path('login/', auth_views.LoginView.as_view(template_name='alumnos/registration/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('register/', views.register, name='register'),
]
