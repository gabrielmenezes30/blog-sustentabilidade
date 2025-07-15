from django.contrib import admin
from django.utils.html import format_html
from .models import Categoria, Post, Comentario, DicaSustentavel

@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ['nome', 'slug', 'cor_preview', 'cor', 'total_posts']
    list_editable = ['cor']
    prepopulated_fields = {'slug': ('nome',)}
    search_fields = ['nome']
    
    def cor_preview(self, obj):
        return format_html(
            '<div style="width: 20px; height: 20px; background-color: {}; border-radius: 50%;"></div>',
            obj.cor
        )
    cor_preview.short_description = 'Cor'
    
    def total_posts(self, obj):
        return obj.posts.filter(status='publicado').count()
    total_posts.short_description = 'Posts Publicados'

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ['titulo', 'autor', 'categoria', 'status', 'data_publicacao', 'visualizacoes', 'destaque']
    list_filter = ['status', 'categoria', 'destaque', 'data_criacao', 'data_publicacao']
    list_editable = ['status', 'destaque']
    search_fields = ['titulo', 'resumo', 'conteudo']
    prepopulated_fields = {'slug': ('titulo',)}
    date_hierarchy = 'data_publicacao'
    ordering = ['-data_criacao']
    
    fieldsets = (
        ('Informações Básicas', {
            'fields': ('titulo', 'slug', 'autor', 'categoria')
        }),
        ('Conteúdo', {
            'fields': ('resumo', 'conteudo', 'imagem_destaque')
        }),
        ('Configurações', {
            'fields': ('status', 'destaque'),
            'classes': ('collapse',)
        }),
        ('Estatísticas', {
            'fields': ('visualizacoes',),
            'classes': ('collapse',)
        })
    )
    
    readonly_fields = ['visualizacoes']

@admin.register(Comentario)
class ComentarioAdmin(admin.ModelAdmin):
    list_display = ['nome', 'post', 'data_criacao', 'ativo']
    list_filter = ['ativo', 'data_criacao']
    list_editable = ['ativo']
    search_fields = ['nome', 'email', 'conteudo']
    date_hierarchy = 'data_criacao'
    ordering = ['-data_criacao']

@admin.register(DicaSustentavel)
class DicaSustentavelAdmin(admin.ModelAdmin):
    list_display = ['titulo', 'categoria', 'dificuldade', 'tempo_estimado', 'ativa']
    list_filter = ['categoria', 'dificuldade', 'ativa', 'data_criacao']
    list_editable = ['ativa']
    search_fields = ['titulo', 'descricao']
    date_hierarchy = 'data_criacao'
    ordering = ['-data_criacao']
    
    fieldsets = (
        ('Informações Básicas', {
            'fields': ('titulo', 'categoria', 'dificuldade', 'tempo_estimado')
        }),
        ('Conteúdo', {
            'fields': ('descricao', 'impacto_ambiental')
        }),
        ('Configurações', {
            'fields': ('ativa',),
            'classes': ('collapse',)
        })
    )

# Personalização do admin
admin.site.site_header = 'Blog Sustentabilidade'
admin.site.site_title = 'Admin Sustentabilidade'
admin.site.index_title = 'Painel Administrativo'
