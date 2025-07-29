from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.models import User

def login_view(request):
    """View para login do usuário"""
    if request.user.is_authenticated:
        return redirect('blog:home')
    
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'Bem-vindo de volta, {user.username}!')
                next_url = request.GET.get('next', 'blog:home')
                return redirect(next_url)
            else:
                messages.error(request, 'Usuário ou senha inválidos.')
        else:
            messages.error(request, 'Por favor, corrija os erros abaixo.')
    else:
        form = AuthenticationForm()
    
    return render(request, 'accounts/login.html', {'form': form})

def register_view(request):
    """View para registro de novo usuário"""
    if request.user.is_authenticated:
        return redirect('blog:home')
    
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            username = form.cleaned_data.get('username')
            messages.success(request, f'Conta criada com sucesso para {username}!')
            login(request, user)
            return redirect('blog:home')
        else:
            messages.error(request, 'Por favor, corrija os erros abaixo.')
    else:
        form = UserCreationForm()
    
    return render(request, 'accounts/register.html', {'form': form})

def logout_view(request):
    """View para logout do usuário"""
    if request.user.is_authenticated:
        username = request.user.username
        logout(request)
        messages.success(request, f'Até logo, {username}!')
    return redirect('blog:home')

@login_required
def profile_view(request):
    """View para perfil do usuário"""
    from apps.models import CalculoPegadaCarbono
    
    # Buscar histórico de cálculos do usuário
    calculos_usuario = CalculoPegadaCarbono.objects.filter(
        usuario=request.user
    ).order_by('-data_calculo')[:10]  # Últimos 10 cálculos
    
    # Estatísticas do usuário
    total_calculos = calculos_usuario.count()
    
    # Calcular evolução se houver pelo menos 2 cálculos
    evolucao = None
    if total_calculos >= 2:
        ultimo_calculo = calculos_usuario.first()
        penultimo_calculo = calculos_usuario[1]
        diferenca = ultimo_calculo.pegada_total_anual - penultimo_calculo.pegada_total_anual
        percentual = (diferenca / penultimo_calculo.pegada_total_anual) * 100
        evolucao = {
            'diferenca': diferenca,
            'percentual': percentual,
            'melhorou': diferenca < 0
        }
    
    context = {
        'user': request.user,
        'calculos_usuario': calculos_usuario,
        'total_calculos': total_calculos,
        'evolucao': evolucao,
    }
    
    return render(request, 'accounts/profile.html', context)
