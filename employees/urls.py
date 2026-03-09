from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [

    

    path('login/',auth_views.LoginView.as_view(template_name='login.html'),name='login'),
    path('register/',views.register,name='register'),
    path('logout/',auth_views.LogoutView.as_view(),name='logout'),

    path('',views.employee_list,name='employee_list'),
    path('add/',views.add_employee,name='add_employee'),
    path('edit/<int:id>/',views.edit_employee,name='edit_employee'),
    path('delete/<int:id>/',views.delete_employee,name='delete_employee'),
    path("register/",views.register,name='register'),
]