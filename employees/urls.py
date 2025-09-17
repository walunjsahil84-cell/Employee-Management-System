from django.urls import path
from . import views

urlpatterns = [
    path('signup/',views.signup,name='signup'),
    path('login/',views.login,name='login'),
    path('read/',views.employee_list,name='employee_list'),
    path('add/',views.employee_create,name='employee_create'),
    path('edit/<int:pk>/',views.employee_update,name='employee_update'),
    path('delete/<int:pk>/',views.employee_delete,name='employee_delete'),
    path('logout/',views.logout_page,name='logout'),
]
