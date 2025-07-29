from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q, Count
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from datetime import datetime, timedelta
from django.utils import timezone

from .models import Post, Categoria, DicaSustentavel, Comentario
from .forms import PostForm, CategoriaForm, DicaSustentavelForm


def is_staff(user):
    """Verifica se o usuário é staff"""
    return user.is_staff or user.is_superuser


@login_required
@user_passes_test(is_staff)
def dashboard_home(request):
    """Dashboard principal com estatísticas"""
    
    # Estatísticas básicas
    total_posts = Post.objects.count()
    posts_publicados = Post.objects.filter(status='publicado').count()
    total_categorias = Categoria.objects.count()
    total_dicas = DicaSustentavel.objects.count()
    total_comentarios = Comentario.objects.count()
    
    # Posts mais visualizados
    posts_populares = Post.objects.filter(status='publicado').order_by('-visualizacoes')[:5]
    
    # Posts recentes
    posts_recentes = Post.objects.all().order_by('-data_criacao')[:5]
    
    # Comentários recentes
    comentarios_recentes = Comentario.objects.filter(aprovado=True).order_by('-data_comentario')[:5]
    
    # Estatísticas por categoria
    categorias_stats = Categoria.objects.annotate(
        total_posts=Count('posts')
    ).order_by('-total_posts')
    
    # Dados para gráficos - posts por mês
    posts_por_mes = []
    for i in range(6):
        data = timezone.now() - timedelta(days=30*i)
        inicio_mes = data.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
        if i == 0:
            fim_mes = timezone.now()
        else:
            fim_mes = inicio_mes.replace(month=inicio_mes.month + 1) - timedelta(days=1)
        
        count = Post.objects.filter(
            data_criacao__gte=inicio_mes,
            data_criacao__lte=fim_mes
        ).count()
        
        posts_por_mes.append({
            'mes': inicio_mes.strftime('%b'),
            'count': count
        })
    
    posts_por_mes.reverse()
    
    context = {
        'total_posts': total_posts,
        'posts_publicados': posts_publicados,
        'total_categorias': total_categorias,
        'total_dicas': total_dicas,
        'total_comentarios': total_comentarios,
        'posts_populares': posts_populares,
        'posts_recentes': posts_recentes,
        'comentarios_recentes': comentarios_recentes,
        'categorias_stats': categorias_stats,
        'posts_por_mes': posts_por_mes,
    }
    
    return render(request, 'dashboard/home.html', context)


@login_required
@user_passes_test(is_staff)
def dashboard_posts(request):
    """Lista e gerencia posts"""
    query = request.GET.get('q', '')
    categoria_id = request.GET.get('categoria', '')
    status = request.GET.get('status', '')
    
    posts = Post.objects.all()
    
    if query:
        posts = posts.filter(
            Q(titulo__icontains=query) |
            Q(resumo__icontains=query) |
            Q(conteudo__icontains=query)
        )
    
    if categoria_id:
        posts = posts.filter(categoria_id=categoria_id)
    
    if status:
        posts = posts.filter(status=status)
    
    posts = posts.order_by('-data_criacao')
    
    # Paginação
    paginator = Paginator(posts, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    categorias = Categoria.objects.all()
    
    context = {
        'page_obj': page_obj,
        'categorias': categorias,
        'query': query,
        'categoria_id': categoria_id,
        'status': status,
    }
    
    return render(request, 'dashboard/posts.html', context)


@login_required
@user_passes_test(is_staff)
def dashboard_post_create(request):
    """Criar novo post"""
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.autor = request.user
            if post.status == 'publicado' and not post.data_publicacao:
                post.data_publicacao = timezone.now()
            post.save()
            messages.success(request, 'Post criado com sucesso!')
            return redirect('blog:dashboard_posts')
    else:
        form = PostForm()
    
    return render(request, 'dashboard/post_form.html', {
        'form': form,
        'title': 'Criar Post',
        'action': 'Criar'
    })


@login_required
@user_passes_test(is_staff)
def dashboard_post_edit(request, post_id):
    """Editar post"""
    post = get_object_or_404(Post, id=post_id)
    
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES, instance=post)
        if form.is_valid():
            post = form.save(commit=False)
            if post.status == 'publicado' and not post.data_publicacao:
                post.data_publicacao = timezone.now()
            post.save()
            messages.success(request, 'Post atualizado com sucesso!')
            return redirect('blog:dashboard_posts')
    else:
        form = PostForm(instance=post)
    
    return render(request, 'dashboard/post_form.html', {
        'form': form,
        'post': post,
        'title': 'Editar Post',
        'action': 'Atualizar'
    })


@login_required
@user_passes_test(is_staff)
def dashboard_post_delete(request, post_id):
    """Deletar post"""
    post = get_object_or_404(Post, id=post_id)
    
    if request.method == 'POST':
        post.delete()
        messages.success(request, 'Post deletado com sucesso!')
        return redirect('blog:dashboard_posts')
    
    return render(request, 'dashboard/post_confirm_delete.html', {'post': post})


@login_required
@user_passes_test(is_staff)
def dashboard_categorias(request):
    """Lista e gerencia categorias"""
    categorias = Categoria.objects.annotate(
        total_posts=Count('posts')
    ).order_by('nome')
    
    return render(request, 'dashboard/categorias.html', {
        'categorias': categorias
    })


@login_required
@user_passes_test(is_staff)
def dashboard_categoria_create(request):
    """Criar nova categoria"""
    if request.method == 'POST':
        form = CategoriaForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Categoria criada com sucesso!')
            return redirect('blog:dashboard_categorias')
    else:
        form = CategoriaForm()
    
    return render(request, 'dashboard/categoria_form.html', {
        'form': form,
        'title': 'Criar Categoria',
        'action': 'Criar'
    })


@login_required
@user_passes_test(is_staff)
def dashboard_categoria_edit(request, categoria_id):
    """Editar categoria"""
    categoria = get_object_or_404(Categoria, id=categoria_id)
    
    if request.method == 'POST':
        form = CategoriaForm(request.POST, instance=categoria)
        if form.is_valid():
            form.save()
            messages.success(request, 'Categoria atualizada com sucesso!')
            return redirect('blog:dashboard_categorias')
    else:
        form = CategoriaForm(instance=categoria)
    
    return render(request, 'dashboard/categoria_form.html', {
        'form': form,
        'categoria': categoria,
        'title': 'Editar Categoria',
        'action': 'Atualizar'
    })


@login_required
@user_passes_test(is_staff)
def dashboard_categoria_delete(request, categoria_id):
    """Deletar categoria"""
    categoria = get_object_or_404(Categoria, id=categoria_id)
    
    if request.method == 'POST':
        categoria.delete()
        messages.success(request, 'Categoria deletada com sucesso!')
        return redirect('blog:dashboard_categorias')
    
    return render(request, 'dashboard/categoria_confirm_delete.html', {'categoria': categoria})


@login_required
@user_passes_test(is_staff)
def dashboard_dicas(request):
    """Lista e gerencia dicas sustentáveis"""
    query = request.GET.get('q', '')
    categoria_id = request.GET.get('categoria', '')
    
    dicas = DicaSustentavel.objects.all()
    
    if query:
        dicas = dicas.filter(
            Q(titulo__icontains=query) |
            Q(descricao__icontains=query)
        )
    
    if categoria_id:
        dicas = dicas.filter(categoria_id=categoria_id)
    
    dicas = dicas.order_by('-data_criacao')
    
    # Paginação
    paginator = Paginator(dicas, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    categorias = Categoria.objects.all()
    
    context = {
        'page_obj': page_obj,
        'categorias': categorias,
        'query': query,
        'categoria_id': categoria_id,
    }
    
    return render(request, 'dashboard/dicas.html', context)


@login_required
@user_passes_test(is_staff)
def dashboard_dica_create(request):
    """Criar nova dica"""
    if request.method == 'POST':
        form = DicaSustentavelForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Dica criada com sucesso!')
            return redirect('blog:dashboard_dicas')
    else:
        form = DicaSustentavelForm()
    
    return render(request, 'dashboard/dica_form.html', {
        'form': form,
        'title': 'Criar Dica',
        'action': 'Criar'
    })


@login_required
@user_passes_test(is_staff)
def dashboard_dica_edit(request, dica_id):
    """Editar dica"""
    dica = get_object_or_404(DicaSustentavel, id=dica_id)
    
    if request.method == 'POST':
        form = DicaSustentavelForm(request.POST, instance=dica)
        if form.is_valid():
            form.save()
            messages.success(request, 'Dica atualizada com sucesso!')
            return redirect('blog:dashboard_dicas')
    else:
        form = DicaSustentavelForm(instance=dica)
    
    return render(request, 'dashboard/dica_form.html', {
        'form': form,
        'dica': dica,
        'title': 'Editar Dica',
        'action': 'Atualizar'
    })


@login_required
@user_passes_test(is_staff)
def dashboard_dica_delete(request, dica_id):
    """Deletar dica"""
    dica = get_object_or_404(DicaSustentavel, id=dica_id)
    
    if request.method == 'POST':
        dica.delete()
        messages.success(request, 'Dica deletada com sucesso!')
        return redirect('blog:dashboard_dicas')
    
    return render(request, 'dashboard/dica_confirm_delete.html', {'dica': dica})


@login_required
@user_passes_test(is_staff)
def dashboard_comentarios(request):
    """Lista e gerencia comentários"""
    comentarios = Comentario.objects.all().order_by('-data_comentario')
    
    # Paginação
    paginator = Paginator(comentarios, 15)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    return render(request, 'dashboard/comentarios.html', {
        'page_obj': page_obj
    })


@csrf_exempt
@login_required
@user_passes_test(is_staff)
def dashboard_comentario_toggle(request):
    """Aprovar/reprovar comentário via AJAX"""
    if request.method == 'POST':
        data = json.loads(request.body)
        comentario_id = data.get('comentario_id')
        
        comentario = get_object_or_404(Comentario, id=comentario_id)
        comentario.aprovado = not comentario.aprovado
        comentario.save()
        
        return JsonResponse({
            'success': True,
            'aprovado': comentario.aprovado
        })
    
    return JsonResponse({'success': False})


@login_required
@user_passes_test(is_staff)
def dashboard_dica_toggle(request, dica_id):
    """Toggle status ativo/inativo de uma dica"""
    if request.method == 'POST':
        dica = get_object_or_404(DicaSustentavel, id=dica_id)
        dica.ativa = not dica.ativa
        dica.save()
        
        return JsonResponse({
            'success': True,
            'ativa': dica.ativa
        })
    
    return JsonResponse({'success': False})


@login_required
@user_passes_test(is_staff)
def dashboard_excluir_posts(request):
    """Excluir múltiplos posts selecionados"""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            post_ids = data.get('post_ids', [])
            
            if post_ids:
                Post.objects.filter(id__in=post_ids).delete()
                messages.success(request, f'{len(post_ids)} post(s) excluído(s) com sucesso!')
                return JsonResponse({'success': True})
            
        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)})
    
    return JsonResponse({'success': False})
