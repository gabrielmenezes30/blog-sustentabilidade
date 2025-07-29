from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

app_name = 'accounts'

urlpatterns = [
    # Autenticação
    path('login/', views.login_view, name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='blog:home'), name='logout'),
    path('cadastro/', views.cadastro, name='cadastro'),
    
    # Perfil
    path('perfil/', views.perfil, name='perfil'),
    path('perfil/editar/', views.editar_perfil, name='editar_perfil'),
    
    # Acessibilidade
    path('acessibilidade/salvar/', views.configuracoes_acessibilidade, name='salvar_acessibilidade'),
    
    # Gamificação
    path('emblemas/', views.emblemas, name='emblemas'),
    path('emblemas/marcar-visualizados/', views.marcar_emblemas_visualizados, name='marcar_emblemas_visualizados'),
    path('ranking/', views.ranking, name='ranking'),
    path('metricas/', views.metricas_detalhadas, name='metricas'),
    path('historico-calculos/', views.historico_calculos, name='historico_calculos'),
    
    # API endpoints
    path('api/usuario/<int:user_id>/', views.api_progresso, name='usuario_api'),
    path('api/ranking/', views.api_progresso, name='ranking_api'),
    path('api/metricas/<int:user_id>/', views.api_progresso, name='metricas_api'),
    
    # Reset de senha
    path('password-reset/', 
         auth_views.PasswordResetView.as_view(
             template_name='accounts/password_reset.html',
             email_template_name='accounts/password_reset_email.html',
             subject_template_name='accounts/password_reset_subject.txt',
             success_url='/accounts/password-reset/done/'
         ), 
         name='password_reset'),
    
    path('password-reset/done/', 
         auth_views.PasswordResetDoneView.as_view(
             template_name='accounts/password_reset_done.html'
         ), 
         name='password_reset_done'),
    
    path('password-reset-confirm/<uidb64>/<token>/', 
         auth_views.PasswordResetConfirmView.as_view(
             template_name='accounts/password_reset_confirm.html',
             success_url='/accounts/password-reset-complete/'
         ), 
         name='password_reset_confirm'),
    
    path('password-reset-complete/', 
         auth_views.PasswordResetCompleteView.as_view(
             template_name='accounts/password_reset_complete.html'
         ), 
         name='password_reset_complete'),
    
    # Mudança de senha
    path('password-change/', 
         auth_views.PasswordChangeView.as_view(
             template_name='accounts/password_change.html',
             success_url='/accounts/perfil/'
         ), 
         name='password_change'),
]
