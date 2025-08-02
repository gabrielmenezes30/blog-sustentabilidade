from django.shortcuts import render, get_object_or_404, redirect
from django.core.paginator import Paginator
from django.db.models import Q
from django.contrib import messages
from django.utils import timezone
from .models import Post, Categoria, Comentario, DicaSustentavel
from .forms import ComentarioForm

def home(request):
    """Página inicial do blog"""
    posts_destaque = Post.objects.filter(status='publicado', destaque=True)[:3]
    posts_recentes = Post.objects.filter(status='publicado')[:6]
    dicas_aleatorias = DicaSustentavel.objects.filter(ativa=True).order_by('?')[:4]
    categorias = Categoria.objects.all()
    
    context = {
        'posts_destaque': posts_destaque,
        'posts_recentes': posts_recentes,
        'dicas_aleatorias': dicas_aleatorias,
        'categorias': categorias,
    }
    return render(request, 'blog/home.html', context)

def lista_posts(request):
    """Lista todos os posts publicados"""
    posts_list = Post.objects.filter(status='publicado')
    categoria_slug = request.GET.get('categoria')
    busca = request.GET.get('busca')
    
    if categoria_slug:
        categoria = get_object_or_404(Categoria, slug=categoria_slug)
        posts_list = posts_list.filter(categoria=categoria)
    
    if busca:
        posts_list = posts_list.filter(
            Q(titulo__icontains=busca) | 
            Q(resumo__icontains=busca) | 
            Q(conteudo__icontains=busca)
        )
    
    paginator = Paginator(posts_list, 9)  # 9 posts por página
    page_number = request.GET.get('page')
    posts = paginator.get_page(page_number)
    
    categorias = Categoria.objects.all()
    
    context = {
        'posts': posts,
        'categorias': categorias,
        'categoria_atual': categoria_slug,
        'busca_atual': busca,
    }
    return render(request, 'blog/lista_posts.html', context)

def detalhe_post(request, slug):
    """Exibe o detalhe de um post específico"""
    post = get_object_or_404(Post, slug=slug, status='publicado')
    
    # Incrementar visualizações
    post.visualizacoes += 1
    post.save(update_fields=['visualizacoes'])
    
    # Comentários
    comentarios = post.comentarios.filter(ativo=True)
    novo_comentario = None
    
    if request.method == 'POST':
        form_comentario = ComentarioForm(data=request.POST)
        if form_comentario.is_valid():
            novo_comentario = form_comentario.save(commit=False)
            novo_comentario.post = post
            novo_comentario.save()
            messages.success(request, 'Seu comentário foi adicionado com sucesso!')
            return redirect('blog:post_detail', slug=post.slug)
    else:
        form_comentario = ComentarioForm()
    
    # Posts relacionados da mesma categoria
    posts_relacionados = Post.objects.filter(
        categoria=post.categoria, 
        status='publicado'
    ).exclude(id=post.id)[:3]
    
    context = {
        'post': post,
        'comentarios': comentarios,
        'novo_comentario': novo_comentario,
        'form_comentario': form_comentario,
        'posts_relacionados': posts_relacionados,
    }
    return render(request, 'blog/detalhe_post.html', context)

def lista_categorias(request):
    """Lista todas as categorias"""
    categorias = Categoria.objects.all()
    
    context = {
        'categorias': categorias,
    }
    return render(request, 'blog/lista_categorias.html', context)

def dicas_sustentaveis(request):
    """Lista todas as dicas sustentáveis"""
    dicas_list = DicaSustentavel.objects.filter(ativa=True)
    categoria_slug = request.GET.get('categoria')
    dificuldade = request.GET.get('dificuldade')
    
    if categoria_slug:
        categoria = get_object_or_404(Categoria, slug=categoria_slug)
        dicas_list = dicas_list.filter(categoria=categoria)
    
    if dificuldade:
        dicas_list = dicas_list.filter(dificuldade=dificuldade)
    
    paginator = Paginator(dicas_list, 12)  # 12 dicas por página
    page_number = request.GET.get('page')
    dicas = paginator.get_page(page_number)
    
    categorias = Categoria.objects.all()
    dificuldades = DicaSustentavel.DIFICULDADE_CHOICES
    
    context = {
        'dicas': dicas,
        'categorias': categorias,
        'dificuldades': dificuldades,
        'categoria_atual': categoria_slug,
        'dificuldade_atual': dificuldade,
    }
    return render(request, 'blog/dicas_sustentaveis.html', context)

def sobre(request):
    """Página sobre o blog"""
    return render(request, 'blog/sobre.html')

def metodologia(request):
    """Página de metodologia da calculadora de pegada de carbono"""
    return render(request, 'blog/metodologia.html')
