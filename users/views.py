from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User


def sign_in(request):
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        password = request.POST.get('password', '')
        user = authenticate(request, username=name, password=password)
        if user is not None:
            login(request, user)
            return redirect('main:index')
        return render(request, 'main/index.html', {
            'sign_in_error': 'Неверные данные для входа',
        })
    return redirect('main:index')


def sign_up(request):
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        password = request.POST.get('password', '')
        if not name or not password:
            return render(request, 'main/index.html', {
                'sign_up_error': 'Заполните все поля',
            })
        if User.objects.filter(username=name).exists():
            return render(request, 'main/index.html', {
                'sign_up_error': 'Имя занято',
            })
        user = User.objects.create_user(username=name, password=password)
        login(request, user)
        return redirect('main:index')
    return redirect('main:index')


def sign_out(request):
    logout(request)
    return redirect('main:index')