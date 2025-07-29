from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from .models import CalculoPegadaCarbono, DicaReducaoCarbono
from .forms import CalculadoraPegadaCarbonoForm

def lista_apps(request):
    """Lista todos os apps/ferramentas disponíveis"""
    apps_disponiveis = [
        {
            'nome': 'Calculadora de Pegada de Carbono',
            'descricao': 'Calcule sua pegada de carbono e descubra como reduzi-la',
            'icone': 'fas fa-calculator',
            'url': 'apps:calculadora_carbono',
            'categoria': 'Sustentabilidade',
            'dificuldade': 'Fácil',
            'tempo': '5 minutos'
        },
        # Futuros apps podem ser adicionados aqui
    ]
    
    return render(request, 'apps/lista_apps.html', {
        'apps_disponiveis': apps_disponiveis
    })

def calculadora_carbono(request):
    """Calculadora de pegada de carbono"""
    if request.method == 'POST':
        form = CalculadoraPegadaCarbonoForm(request.POST)
        if form.is_valid():
            calculo = form.save(commit=False)
            
            # Associar usuário se estiver logado
            if request.user.is_authenticated:
                calculo.usuario = request.user
            
            calculo.save()
            
            # Calcular a pegada de carbono
            pegada_mensal = calculo.calcular_pegada()
            
            # Se usuário está logado, processar gamificação
            if request.user.is_authenticated:
                from accounts.services import GamificacaoService
                try:
                    # Processar novo cálculo para gamificação
                    GamificacaoService.processar_novo_calculo(request.user, calculo)
                    
                    # Adicionar XP por fazer o cálculo
                    request.user.adicionar_experiencia(50, 'Cálculo de pegada de carbono realizado')
                    
                    messages.success(request, '🎉 Você ganhou 50 XP por calcular sua pegada de carbono!')
                except Exception as e:
                    # Log do erro mas não interrompe o fluxo
                    print(f"Erro na gamificação: {e}")
            
            # Redirecionar para página de resultados
            return redirect('apps:resultado_carbono', calculo_id=calculo.id)
    else:
        form = CalculadoraPegadaCarbonoForm()
    
    # Dicas gerais para mostrar na página
    dicas_gerais = DicaReducaoCarbono.objects.filter(ativa=True)[:6]
    
    context = {
        'form': form,
        'dicas_gerais': dicas_gerais,
        'medias': {
            'brasileira_anual': 2300,
            'mundial_anual': 4800,
        }
    }
    
    return render(request, 'apps/calculadora_carbono.html', context)

def resultado_carbono(request, calculo_id):
    """Exibe os resultados do cálculo de pegada de carbono"""
    calculo = get_object_or_404(CalculoPegadaCarbono, id=calculo_id)
    
    # Informações do perfil se usuário logado
    perfil_info = None
    emblemas_conquistados = []
    nivel_atual = None
    
    if request.user.is_authenticated and calculo.usuario == request.user:
        try:
            from accounts.models import MetricasUsuario, UsuarioEmblema
            metricas = MetricasUsuario.objects.get(usuario=request.user)
            emblemas_conquistados = UsuarioEmblema.objects.filter(
                usuario=request.user, 
                visualizado=False
            ).select_related('emblema')[:3]  # Últimos 3 emblemas
            
            nivel_atual = request.user.get_nivel_display()
            
            perfil_info = {
                'nivel': nivel_atual,
                'xp': request.user.pontos_sustentabilidade,
                'proximos_xp': request.user.xp_para_proximo_nivel(),
                'total_calculos': request.user.calculos_carbono.count(),
                'emblemas_novos': emblemas_conquistados.count(),
            }
        except:
            pass  # Não interrompe se houver erro
    
    # Obter comparações
    comparacao = calculo.get_comparacao_media()
    
    # Buscar dicas personalizadas baseadas no perfil
    dicas_personalizadas = []
    
    # Dicas de transporte se pegada alta
    if calculo.pegada_transporte > 100:  # kg CO2/mês
        dicas_transporte = DicaReducaoCarbono.objects.filter(
            categoria='transporte', 
            ativa=True
        ).order_by('-reducao_estimada_kg_ano')[:2]
        dicas_personalizadas.extend(dicas_transporte)
    
    # Dicas de energia se pegada alta
    if calculo.pegada_energia > 50:  # kg CO2/mês
        dicas_energia = DicaReducaoCarbono.objects.filter(
            categoria='energia', 
            ativa=True
        ).order_by('-reducao_estimada_kg_ano')[:2]
        dicas_personalizadas.extend(dicas_energia)
    
    # Dicas de alimentação baseadas na dieta
    if calculo.tipo_dieta in ['carnivora', 'onivora']:
        dicas_alimentacao = DicaReducaoCarbono.objects.filter(
            categoria='alimentacao', 
            ativa=True
        ).order_by('-reducao_estimada_kg_ano')[:2]
        dicas_personalizadas.extend(dicas_alimentacao)
    
    # Dicas de consumo se pegada alta
    if calculo.pegada_consumo > 30:  # kg CO2/mês
        dicas_consumo = DicaReducaoCarbono.objects.filter(
            categoria='consumo', 
            ativa=True
        ).order_by('-reducao_estimada_kg_ano')[:2]
        dicas_personalizadas.extend(dicas_consumo)
    
    # Se não temos dicas suficientes, pegar algumas gerais
    if len(dicas_personalizadas) < 3:
        dicas_gerais = DicaReducaoCarbono.objects.filter(
            ativa=True
        ).exclude(
            id__in=[d.id for d in dicas_personalizadas]
        ).order_by('-prioridade', '-reducao_estimada_kg_ano')[:3]
        dicas_personalizadas.extend(dicas_gerais)
      # Limitar a 6 dicas
    dicas_personalizadas = dicas_personalizadas[:6]

    # Buscar posts relacionados do blog
    from blog.models import Post, DicaSustentavel, Categoria
    
    posts_recomendados = []
    dicas_blog = []
    
    # Determinar categorias de foco baseadas na pegada
    categorias_foco = []
    total_anual = calculo.total_co2_ano
    pegada_transporte_anual = calculo.co2_transporte_ano
    pegada_energia_anual = calculo.co2_energia_ano
    pegada_alimentacao_anual = calculo.co2_alimentacao_ano
    
    if pegada_transporte_anual > 1000:
        categorias_foco.append('transporte')
    if pegada_energia_anual > 800:
        categorias_foco.append('energia') 
    if pegada_alimentacao_anual > 600:
        categorias_foco.append('alimentacao')
    if calculo.roupas_novas_mes > 2 or calculo.produtos_eletronicos_ano > 2:
        categorias_foco.append('consumo')
    
    # Mapear categorias de apps para categorias do blog
    mapeamento_categorias = {
        'transporte': ['transporte-verde'],
        'energia': ['energia-renovavel'],
        'alimentacao': ['alimentacao-sustentavel'],
        'consumo': ['reciclagem', 'vida-sustentavel'],
    }
    
    # Buscar posts por categoria de foco
    slugs_categorias_blog = []
    for categoria in categorias_foco:
        if categoria in mapeamento_categorias:
            slugs_categorias_blog.extend(mapeamento_categorias[categoria])
    
    # Adicionar uma categoria padrão se não há foco específico
    if not slugs_categorias_blog:
        slugs_categorias_blog = ['vida-sustentavel']
    
    # Buscar posts relacionados
    try:
        categorias_blog = Categoria.objects.filter(slug__in=slugs_categorias_blog)
        if categorias_blog.exists():
            posts_recomendados = Post.objects.filter(
                categoria__in=categorias_blog,
                status='publicado'
            ).order_by('-data_publicacao')[:3]
    except:
        pass
    
    # Se não encontrou posts específicos, buscar posts em destaque
    if not posts_recomendados:
        try:
            posts_recomendados = Post.objects.filter(
                status='publicado',
                destaque=True
            ).order_by('-data_publicacao')[:3]
        except:
            posts_recomendados = []
    
    # Buscar dicas sustentáveis do blog relacionadas
    try:
        if slugs_categorias_blog and categorias_blog.exists():
            dicas_blog = DicaSustentavel.objects.filter(
                categoria__slug__in=slugs_categorias_blog
            )[:4]
        
        # Complementar com dicas aleatórias se necessário
        if len(dicas_blog) < 4:
            dicas_extras = DicaSustentavel.objects.exclude(
                id__in=[d.id for d in dicas_blog] if dicas_blog else []
            ).order_by('?')[:4-len(dicas_blog)]
            dicas_blog = list(dicas_blog) + list(dicas_extras)
    except:
        # Se houver erro, buscar dicas aleatórias
        try:
            dicas_blog = DicaSustentavel.objects.all().order_by('?')[:4]
        except:
            dicas_blog = []

    # Dicas adicionais do banco de dados
    dicas_adicionais = DicaReducaoCarbono.objects.filter(ativa=True).order_by('?')[:8]
    
    # Preparar dados para gráficos
    dados_grafico = {
        'categorias': ['Transporte', 'Energia', 'Alimentação', 'Consumo'],
        'valores': [
            round(calculo.pegada_transporte, 1),
            round(calculo.pegada_energia, 1),
            round(calculo.pegada_alimentacao, 1),
            round(calculo.pegada_consumo, 1)
        ],
        'cores': ['#FF6384', '#36A2EB', '#FFCE56', '#4BC0C0']
    }
    
    # Calcular comparações para o template
    total_anual = calculo.total_co2_ano
    comparacoes = {
        'mundial': {
            'valor': 4800,
            'diferenca': abs(total_anual - 4800),
            'acima': total_anual > 4800
        },
        'brasileira': {
            'valor': 2300,
            'diferenca': abs(total_anual - 2300),
            'acima': total_anual > 2300
        },
        'meta': {
            'valor': 2000,
            'diferenca': abs(total_anual - 2000),
            'acima': total_anual > 2000
        }
    }
    
    # Calcular porcentagem para o progresso
    progress_percentage = min((total_anual / 2000) * 100, 100)
    
    context = {
        'calculo': calculo,
        'comparacao': comparacao,
        'dicas_personalizadas': dicas_personalizadas,
        'dicas_adicionais': dicas_adicionais,
        'posts_recomendados': posts_recomendados,
        'dicas_blog': dicas_blog,
        'dados_grafico': dados_grafico,
        'comparacoes': comparacoes,
        'progress_percentage': progress_percentage,
        'categorias_foco': categorias_foco,
        'perfil_info': perfil_info,
        'emblemas_conquistados': emblemas_conquistados,
        'nivel_atual': nivel_atual,
    }
    
    return render(request, 'apps/resultado_carbono.html', context)

@csrf_exempt
def api_calcular_pegada(request):
    """API para calcular pegada rapidamente via AJAX"""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            
            # Fatores de emissão simplificados
            fatores = {
                'carro_km': 0.12,
                'eletricidade_kwh': 0.074,
                'dieta_carnivora': 70,
                'dieta_vegetariana': 30,
            }
            
            # Cálculo simplificado
            km_carro = float(data.get('km_carro', 0))
            kwh_eletricidade = float(data.get('kwh_eletricidade', 0))
            tipo_dieta = data.get('tipo_dieta', 'onivora')
            
            pegada_transporte = km_carro * fatores['carro_km']
            pegada_energia = kwh_eletricidade * fatores['eletricidade_kwh']
            pegada_alimentacao = fatores.get(f'dieta_{tipo_dieta}', 50)
            
            pegada_total = pegada_transporte + pegada_energia + pegada_alimentacao
            
            return JsonResponse({
                'success': True,
                'pegada_total': round(pegada_total, 2),
                'pegada_transporte': round(pegada_transporte, 2),
                'pegada_energia': round(pegada_energia, 2),
                'pegada_alimentacao': round(pegada_alimentacao, 2),
            })
            
        except Exception as e:
            return JsonResponse({
                'success': False,
                'error': str(e)
            })
    
    return JsonResponse({'success': False, 'error': 'Método não permitido'})

def comparar_calculos(request):
    """Página para comparar diferentes cálculos salvos"""
    calculos_recentes = CalculoPegadaCarbono.objects.all().order_by('-data_calculo')[:10]
    
    # Estatísticas gerais
    if calculos_recentes:
        pegadas = [c.pegada_total_mensal for c in calculos_recentes]
        media_geral = sum(pegadas) / len(pegadas)
        maior_pegada = max(pegadas)
        menor_pegada = min(pegadas)
    else:
        media_geral = maior_pegada = menor_pegada = 0
    
    context = {
        'calculos_recentes': calculos_recentes,
        'estatisticas': {
            'total_calculos': calculos_recentes.count(),
            'media_geral': round(media_geral, 1),
            'maior_pegada': round(maior_pegada, 1),
            'menor_pegada': round(menor_pegada, 1),
        }
    }
    
    return render(request, 'apps/comparar_calculos.html', context)
