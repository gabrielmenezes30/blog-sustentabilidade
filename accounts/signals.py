from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth import get_user_model
from django.db import transaction
from .models import MetricasUsuario, AcessibilidadeUsuario
from .services import GamificacaoService

User = get_user_model()


@receiver(post_save, sender=User)
def criar_metricas_usuario(sender, instance, created, **kwargs):
    """Cria métricas e configurações de acessibilidade para novos usuários"""
    if created:
        try:
            with transaction.atomic():
                # Criar métricas primeiro
                metricas, metricas_created = MetricasUsuario.objects.get_or_create(
                    usuario=instance,
                    defaults={
                        'calculos_realizados': 0,
                        'reducao_total_alcancada': 0.0,
                        'meta_anual': 0.0,
                        'sequencia_melhorias': 0,
                        'historico_mensal': {}
                    }
                )
                
                # Criar configurações de acessibilidade
                acessibilidade, acess_created = AcessibilidadeUsuario.objects.get_or_create(
                    usuario=instance,
                    defaults={
                        'tema': 'light',
                        'tamanho_fonte': 'normal',
                        'alto_contraste': False,
                        'reducao_animacoes': False,
                        'navegacao_teclado': True
                    }
                )
                
                # Verificar emblemas iniciais apenas se as métricas foram realmente criadas
                if metricas_created:
                    # Aguardar um ciclo para garantir que tudo foi salvo
                    transaction.on_commit(lambda: GamificacaoService.verificar_emblemas_usuario(instance))
                    
        except Exception as e:
            # Se der erro, não quebra o cadastro
            print(f"Erro ao criar dados do usuário {instance.username}: {e}")
            pass
