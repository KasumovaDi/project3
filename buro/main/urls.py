from django.urls import path
from . import views
from django.contrib.auth import views as auth_views
from .views import custom_login
from .views import custom_logout
from .views import create_project, edit_project, delete_project
from .views import delete_account
from .views import search_projects

urlpatterns = [
    path('', views.index, name='index'),
    path('project/', views.project, name='project'),
    path('about/', views.about, name='about'),
    path('contacts/', views.contacts, name='contacts'),
    path('team/', views.team, name='team'),
    path('login/', auth_views.LoginView.as_view(template_name='main/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('logout/', custom_logout, name='logout'),
    path('register/', views.register_view, name='register'),
    path('profile/', views.profile, name='profile'),
    path('login/', custom_login, name='login'),
    path('create-project/', create_project, name='create_project'),
    path('edit-project/<int:project_id>/', edit_project, name='edit_project'),
    path('delete-project/<int:project_id>/', delete_project, name='delete_project'),
    path('delete-account/', delete_account, name='delete_account'),
    path('search/', search_projects, name='search_projects')
]
