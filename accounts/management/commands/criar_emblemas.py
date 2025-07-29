from django.core.management.base import BaseCommand
from accounts.services import EmblemaService


class Command(BaseCommand):
    help = 'Cria os emblemas iniciais do sistema de gamificação'

    def handle(self, *args, **options):
        self.stdout.write('Criando emblemas iniciais...')
        
        try:
            EmblemaService.criar_emblemas_iniciais()
            self.stdout.write(
                self.style.SUCCESS('Emblemas criados com sucesso!')
            )
        except Exception as e:
            self.stdout.write(
                self.style.ERROR(f'Erro ao criar emblemas: {e}')
            )
