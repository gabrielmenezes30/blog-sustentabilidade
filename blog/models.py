from django.db import models
from django.conf import settings
from django.urls import reverse
from django.utils import timezone

class Categoria(models.Model):
    nome = models.CharField(max_length=100, unique=True)
    descricao = models.TextField(blank=True)
    slug = models.SlugField(max_length=100, unique=True)
    cor = models.CharField(max_length=7, default='#28a745', help_text='Cor em hexadecimal para a categoria')
    
    class Meta:
        verbose_name = 'Categoria'
        verbose_name_plural = 'Categorias'
        ordering = ['nome']
    
    def __str__(self):
        return self.nome

class Post(models.Model):
    STATUS_CHOICES = [
        ('rascunho', 'Rascunho'),
        ('publicado', 'Publicado'),
    ]
    
    titulo = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True)
    autor = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='posts_blog')
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE, related_name='posts')
    resumo = models.TextField(max_length=300, help_text='Resumo do post (máximo 300 caracteres)')
    conteudo = models.TextField()
    imagem_destaque = models.ImageField(upload_to='posts/', blank=True, null=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='rascunho')
    data_criacao = models.DateTimeField(auto_now_add=True)
    data_atualizacao = models.DateTimeField(auto_now=True)
    data_publicacao = models.DateTimeField(blank=True, null=True)
    visualizacoes = models.PositiveIntegerField(default=0)
    destaque = models.BooleanField(default=False, help_text='Marcar como post em destaque')
    
    class Meta:
        verbose_name = 'Post'
        verbose_name_plural = 'Posts'
        ordering = ['-data_publicacao', '-data_criacao']
    
    def __str__(self):
        return self.titulo
    
    def get_absolute_url(self):
        return reverse('blog:post_detail', kwargs={'slug': self.slug})
    
    def save(self, *args, **kwargs):
        if self.status == 'publicado' and not self.data_publicacao:
            self.data_publicacao = timezone.now()
        super().save(*args, **kwargs)

class Comentario(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comentarios')
    nome = models.CharField(max_length=80)
    email = models.EmailField()
    conteudo = models.TextField()
    data_criacao = models.DateTimeField(auto_now_add=True)
    ativo = models.BooleanField(default=True)
    
    class Meta:
        verbose_name = 'Comentário'
        verbose_name_plural = 'Comentários'
        ordering = ['data_criacao']
    
    def __str__(self):
        return f'Comentário de {self.nome} em {self.post.titulo}'

class DicaSustentavel(models.Model):
    DIFICULDADE_CHOICES = [
        ('facil', 'Fácil'),
        ('medio', 'Médio'),
        ('dificil', 'Difícil'),
    ]
    
    titulo = models.CharField(max_length=200)
    descricao = models.TextField()
    dificuldade = models.CharField(max_length=10, choices=DIFICULDADE_CHOICES, default='facil')
    tempo_estimado = models.CharField(max_length=50, help_text='Ex: 5 minutos, 1 hora, 1 semana')
    impacto_ambiental = models.TextField(help_text='Descreva o impacto positivo desta ação')
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE, related_name='dicas')
    data_criacao = models.DateTimeField(auto_now_add=True)
    ativa = models.BooleanField(default=True)
    
    class Meta:
        verbose_name = 'Dica Sustentável'
        verbose_name_plural = 'Dicas Sustentáveis'
        ordering = ['-data_criacao']
    
    def __str__(self):
        return self.titulo
