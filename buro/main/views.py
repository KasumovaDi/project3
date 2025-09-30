from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login
from .forms import RegistrationForm
from django.contrib import messages
from .forms import ProjectForm
from .models import Project, Project1, Category
from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q

def index(request):
    return render(request, 'main/index.html')

def about(request):
    return render(request, 'main/about.html')

def team(request):
    return render(request, 'main/team.html')

def contacts(request):
    return render(request, 'main/contacts.html')

def project(request):
    return render(request, 'main/project.html')

def register_view(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Вы успешно зарегистрировались!")
            return redirect('project')
        else:
            messages.error(request, "Пожалуйста, исправьте ошибки в форме.")
            print("Форма невалидна, ошибки:", form.errors)
    else:
        form = RegistrationForm()
    return render(request, 'main/register.html', {'form': form})

def custom_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, "Вы успешно вошли в систему!")
            return redirect('project')
        else:
            messages.error(request, "Неверное имя пользователя или пароль.")
    return render(request, 'main/login.html')

def custom_logout(request):
    logout(request)
    messages.success(request, "Вы успешно вышли из системы.")
    return redirect('index')

@login_required
def profile(request):
    return render(request, 'main/profile.html')

@login_required
def create_project(request):
    if request.method == 'POST':
        form = ProjectForm(request.POST)
        if form.is_valid():
            project = form.save(commit=False)
            project.user = request.user
            project.save()
            return redirect('profile')
    else:
        form = ProjectForm()
    return render(request, 'main/create_project.html', {'form': form})

@login_required
def edit_project(request, project_id):
    project = get_object_or_404(Project, id=project_id, user=request.user)
    if request.method == 'POST':
        form = ProjectForm(request.POST, instance=project)
        if form.is_valid():
            form.save()
            return redirect('profile')
    else:
        form = ProjectForm(instance=project)
    return render(request, 'main/edit_project.html', {'form': form})

@login_required
def delete_project(request, project_id):
    project = get_object_or_404(Project, id=project_id, user=request.user)
    if request.method == 'POST':
        project.delete()
        return redirect('profile')
    return render(request, 'main/confirm_delete.html', {'project': project})

@login_required
def delete_account(request):
    if request.method == 'POST':
        user = request.user
        user.delete()
        logout(request)
        messages.success(request, "Ваш аккаунт был успешно удален.")
        return redirect('index')
    return render(request, 'main/confirm_delete_account.html')

def search_projects(request):
    query = request.GET.get('q', '').lower()
    category_id = request.GET.get('category')

    categories = Category.objects.all()
    if query:
        filtered_projects = Project1.objects.filter(
            Q(title__icontains=query) | Q(description__icontains=query)
        )
    else:
        filtered_projects = Project1.objects.all()

    if category_id:
        filtered_projects = filtered_projects.filter(category__id=category_id)
    return render(request, 'main/project.html', {'projects': filtered_projects, 'categories': categories})
