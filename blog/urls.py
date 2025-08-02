from django.urls import path
from . import views

app_name = 'blog'

urlpatterns = [
    path('', views.home, name='home'),
    path('posts/', views.lista_posts, name='lista_posts'),
    path('post/<slug:slug>/', views.detalhe_post, name='post_detail'),
    path('categorias/', views.lista_categorias, name='lista_categorias'),
    path('dicas/', views.dicas_sustentaveis, name='dicas_sustentaveis'),
    path('sobre/', views.sobre, name='sobre'),
    path('metodologia/', views.metodologia, name='metodologia'),
]
