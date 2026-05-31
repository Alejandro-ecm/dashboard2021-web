from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect


def login_view(request):
    if request.user.is_authenticated:
        return redirect('inicio')
    error = None
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect(request.POST.get('next', 'inicio'))
        error = 'Usuario o contraseña incorrectos.'
    return render(request, 'usuarios/login.html', {'error': error, 'next': request.GET.get('next', '')})


def logout_view(request):
    logout(request)
    return redirect('login')
