from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.core.paginator import Paginator
from django.db.models import Q
import json
from datetime import datetime, timedelta
from django.utils import timezone

from .models import CustomUser, Emblema, UsuarioEmblema, MetricasUsuario
from .forms import CustomUserCreationForm, CustomAuthenticationForm, PerfilForm, AcessibilidadeForm
from .services import EmblemaService, GamificacaoService


def cadastro(request):
    """View de cadastro de usuário"""
    if request.user.is_authenticated:
        return redirect('accounts:perfil')
    
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            
            messages.success(request, f'Bem-vindo(a) ao EcoVida, {user.first_name}! Sua jornada sustentável começou!')
            return redirect('accounts:perfil')
    else:
        form = CustomUserCreationForm()
    
    return render(request, 'accounts/cadastro.html', {'form': form})


def login_view(request):
    """View de login"""
    if request.user.is_authenticated:
        return redirect('accounts:perfil')
    
    if request.method == 'POST':
        form = CustomAuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            
            # Atualiza última atividade
            if hasattr(user, 'metricas'):
                user.metricas.ultima_atividade = timezone.now()
                user.metricas.save()
            
            messages.success(request, f'Bem-vindo de volta, {user.first_name}!')
            return redirect(request.GET.get('next', 'accounts:perfil'))
    else:
        form = CustomAuthenticationForm()
    
    return render(request, 'accounts/login.html', {'form': form})


@login_required
def logout_view(request):
    """View de logout"""
    logout(request)
    messages.info(request, 'Você foi desconectado. Volte sempre!')
    return redirect('blog:home')


@login_required
def perfil(request):
    """Página do perfil do usuário com métricas e emblemas"""
    user = request.user
    
    # Garantir que existe objeto de métricas
    metricas, created = MetricasUsuario.objects.get_or_create(usuario=user)
    
    # Buscar emblemas conquistados
    emblemas_conquistados = UsuarioEmblema.objects.filter(usuario=user).select_related('emblema')
    
    # Calcular estatísticas
    estatisticas = {
        'calculos_total': metricas.total_calculos,
        'nivel_atual': user.get_nivel_nome(),
        'experiencia_atual': user.experiencia,
        'experiencia_proximo': user.experiencia_para_proximo_nivel(),
        'percentual_nivel': user.percentual_nivel_atual(),
        'emblemas_total': emblemas_conquistados.count(),
        'pontos_total': user.pontos_sustentabilidade,
        'reducao_alcancada': metricas.reducao_total_alcancada,
        'progresso_meta': metricas.calcular_progresso_meta(),
    }
    
    # Buscar últimos cálculos
    ultimos_calculos = user.calculos_carbono.all()[:5] if hasattr(user, 'calculos_carbono') else []
    
    # Dados para gráfico de progresso mensal
    grafico_dados = {
        'meses': list(metricas.historico_mensal.keys())[-12:],  # Últimos 12 meses
        'valores': list(metricas.historico_mensal.values())[-12:],
    }
    
    context = {
        'user': user,
        'metricas': metricas,
        'estatisticas': estatisticas,
        'emblemas_conquistados': emblemas_conquistados,
        'ultimos_calculos': ultimos_calculos,
        'grafico_dados': grafico_dados,
    }
    
    return render(request, 'accounts/perfil.html', context)


@login_required
def editar_perfil(request):
    """Edição do perfil do usuário"""
    if request.method == 'POST':
        form = PerfilForm(request.POST, request.FILES, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Perfil atualizado com sucesso!')
            return redirect('accounts:perfil')
    else:
        form = PerfilForm(instance=request.user)
    
    return render(request, 'accounts/editar_perfil.html', {'form': form})


@login_required
def configuracoes_acessibilidade(request):
    """Configurações de acessibilidade"""
    user = request.user
    
    if request.method == 'POST':
        form = AcessibilidadeForm(request.POST)
        if form.is_valid():
            preferences = form.save_preferences(user)
            messages.success(request, 'Configurações de acessibilidade salvas!')
            return JsonResponse({'success': True, 'preferences': preferences})
    else:
        # Preencher form com preferências atuais
        initial_data = user.preferencias_acessibilidade or {}
        form = AcessibilidadeForm(initial=initial_data)
    
    return render(request, 'accounts/acessibilidade.html', {'form': form})


@login_required
def emblemas(request):
    """Página de emblemas do usuário"""
    user = request.user
    
    # Emblemas conquistados
    conquistados = UsuarioEmblema.objects.filter(usuario=user).select_related('emblema')
    emblemas_conquistados = [ue.emblema for ue in conquistados]
    
    # Todos os emblemas disponíveis
    todos_emblemas = Emblema.objects.filter(ativo=True)
    
    # Categorizar emblemas
    emblemas_por_tipo = {}
    for emblema in todos_emblemas:
        tipo = emblema.get_tipo_display()
        if tipo not in emblemas_por_tipo:
            emblemas_por_tipo[tipo] = {'conquistados': [], 'pendentes': []}
        
        if emblema in emblemas_conquistados:
            emblemas_por_tipo[tipo]['conquistados'].append(emblema)
        else:
            emblemas_por_tipo[tipo]['pendentes'].append(emblema)
    
    context = {
        'emblemas_por_tipo': emblemas_por_tipo,
        'total_conquistados': len(emblemas_conquistados),
        'total_disponivel': todos_emblemas.count(),
        'percentual_completo': (len(emblemas_conquistados) / todos_emblemas.count()) * 100 if todos_emblemas.count() > 0 else 0,
    }
    
    return render(request, 'accounts/emblemas.html', context)


@login_required
def metricas_detalhadas(request):
    """Página com métricas detalhadas do usuário"""
    user = request.user
    metricas = get_object_or_404(MetricasUsuario, usuario=user)
    
    # Calcular dados para gráficos
    calculos_usuario = user.calculos_carbono.all().order_by('data_calculo') if hasattr(user, 'calculos_carbono') else []
    
    # Dados para gráfico de evolução
    evolucao_dados = {
        'datas': [c.data_calculo.strftime('%Y-%m-%d') for c in calculos_usuario],
        'valores': [float(c.co2_total_ano) for c in calculos_usuario],
        'transportes': [float(c.co2_transporte_ano) for c in calculos_usuario],
        'energia': [float(c.co2_energia_ano) for c in calculos_usuario],
        'alimentacao': [float(c.co2_alimentacao_ano) for c in calculos_usuario],
        'consumo': [float(c.co2_consumo_ano) for c in calculos_usuario],
    }
    
    # Comparação com médias
    media_geral = 4.5  # Média mundial aproximada
    ultimo_calculo = calculos_usuario.last()
    
    comparacao = {
        'usuario': float(ultimo_calculo.co2_total_ano) if ultimo_calculo else 0,
        'media_mundial': media_geral,
        'meta_brasileira': 2.0,  # Meta do Brasil
        'meta_paris': 1.5,  # Meta do Acordo de Paris
    }
    
    context = {
        'metricas': metricas,
        'evolucao_dados': evolucao_dados,
        'comparacao': comparacao,
        'calculos_total': calculos_usuario.count(),
    }
    
    return render(request, 'accounts/metricas.html', context)


@login_required
def ranking(request):
    """Ranking de usuários mais sustentáveis"""
    # Ranking por pontuação
    usuarios_ranking = CustomUser.objects.filter(
        publico=True
    ).order_by('-pontos_sustentabilidade', '-nivel', '-experiencia')[:50]
    
    # Posição do usuário atual
    posicao_usuario = None
    if request.user.publico:
        usuarios_acima = CustomUser.objects.filter(
            publico=True,
            pontos_sustentabilidade__gt=request.user.pontos_sustentabilidade
        ).count()
        posicao_usuario = usuarios_acima + 1
    
    context = {
        'usuarios_ranking': usuarios_ranking,
        'posicao_usuario': posicao_usuario,
        'usuario_no_ranking': request.user.publico,
    }
    
    return render(request, 'accounts/ranking.html', context)


@login_required
@csrf_exempt
def api_progresso(request):
    """API para retornar dados de progresso do usuário"""
    if request.method == 'GET':
        user = request.user
        metricas = get_object_or_404(MetricasUsuario, usuario=user)
        
        data = {
            'nivel': user.nivel,
            'nivel_nome': user.get_nivel_nome(),
            'experiencia': user.experiencia,
            'experiencia_proximo': user.experiencia_para_proximo_nivel(),
            'percentual_nivel': user.percentual_nivel_atual(),
            'pontos': user.pontos_sustentabilidade,
            'calculos_total': metricas.total_calculos,
            'emblemas_total': user.emblemas_conquistados.count(),
        }
        
        return JsonResponse(data)
    
    return JsonResponse({'error': 'Método não permitido'}, status=405)


def perfil_publico(request, username):
    """Perfil público de um usuário"""
    usuario = get_object_or_404(CustomUser, username=username, publico=True)
    metricas = get_object_or_404(MetricasUsuario, usuario=usuario)
    
    # Apenas informações públicas
    emblemas_conquistados = UsuarioEmblema.objects.filter(
        usuario=usuario
    ).select_related('emblema')
    
    estatisticas_publicas = {
        'nivel_atual': usuario.get_nivel_nome(),
        'emblemas_total': emblemas_conquistados.count(),
        'pontos_total': usuario.pontos_sustentabilidade,
        'calculos_total': metricas.total_calculos,
        'membro_desde': usuario.date_joined,
    }
    
    context = {
        'usuario_perfil': usuario,
        'estatisticas': estatisticas_publicas,
        'emblemas_conquistados': emblemas_conquistados,
        'is_own_profile': request.user == usuario,
    }
    
    return render(request, 'accounts/perfil_publico.html', context)


@login_required
def marcar_emblemas_visualizados(request):
    """Marca emblemas como visualizados pelo usuário"""
    if request.method == 'POST':
        UsuarioEmblema.objects.filter(
            usuario=request.user,
            notificado=False
        ).update(notificado=True)
        
        return JsonResponse({'success': True})
    
    return JsonResponse({'success': False})


def salvar_acessibilidade(request):
    """Salva configurações de acessibilidade - alias para configuracoes_acessibilidade"""
    return configuracoes_acessibilidade(request)


def metricas(request):
    """Alias para metricas_detalhadas"""
    return metricas_detalhadas(request)

@login_required
def historico_calculos(request):
    """Exibe histórico de cálculos de pegada de carbono do usuário"""
    user = request.user
    calculos = user.calculos_carbono.all().order_by('-data_calculo') if hasattr(user, 'calculos_carbono') else []
    
    # Estatísticas
    stats = {}
    if calculos:
        valores_anuais = [c.co2_total_ano for c in calculos]
        stats = {
            'total_calculos': len(calculos),
            'menor_pegada': min(valores_anuais),
            'maior_pegada': max(valores_anuais),
            'pegada_atual': valores_anuais[0] if valores_anuais else 0,
            'tendencia': 'melhoria' if len(valores_anuais) > 1 and valores_anuais[0] < valores_anuais[1] else 'estavel'
        }
        
        if len(valores_anuais) > 1:
            stats['reducao_total'] = valores_anuais[-1] - valores_anuais[0]  # Primeiro - último
    
    context = {
        'calculos': calculos,
        'stats': stats,
    }
    
    return render(request, 'accounts/historico_calculos.html', context)
