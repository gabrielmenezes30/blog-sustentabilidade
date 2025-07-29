from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from accounts.models import MetricasUsuario, AcessibilidadeUsuario

User = get_user_model()

class Command(BaseCommand):
    help = 'Cria métricas e configurações de acessibilidade para usuários que não possuem'

    def handle(self, *args, **options):
        users_without_metrics = User.objects.filter(metricas__isnull=True)
        users_without_accessibility = User.objects.filter(acessibilidade__isnull=True)
        
        created_metrics = 0
        created_accessibility = 0
        
        for user in users_without_metrics:
            MetricasUsuario.objects.get_or_create(
                usuario=user,
                defaults={
                    'calculos_realizados': 0,
                    'reducao_total_alcancada': 0.0,
                    'meta_anual': 0.0,
                    'sequencia_melhorias': 0,
                    'historico_mensal': {}
                }
            )
            created_metrics += 1
            
        for user in users_without_accessibility:
            AcessibilidadeUsuario.objects.get_or_create(
                usuario=user,
                defaults={
                    'tema': 'light',
                    'tamanho_fonte': 'normal',
                    'alto_contraste': False,
                    'reducao_animacoes': False,
                    'navegacao_teclado': True
                }
            )
            created_accessibility += 1
            
        self.stdout.write(
            self.style.SUCCESS(
                f'Criadas {created_metrics} métricas e {created_accessibility} configurações de acessibilidade'
            )
        )
