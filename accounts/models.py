from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils import timezone
from datetime import datetime, timedelta
import json

class CustomUser(AbstractUser):
    """Usuário personalizado com campos adicionais para gamificação"""
    
    # Campos pessoais
    bio = models.TextField(max_length=500, blank=True, verbose_name="Biografia")
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True, verbose_name="Avatar")
    data_nascimento = models.DateField(blank=True, null=True, verbose_name="Data de Nascimento")
    
    # Configurações de acessibilidade
    preferencias_acessibilidade = models.JSONField(
        default=dict, 
        blank=True,
        verbose_name="Preferências de Acessibilidade",
        help_text="Configurações como alto contraste, tamanho de fonte, etc."
    )
    
    # Gamificação
    pontos_sustentabilidade = models.PositiveIntegerField(default=0, verbose_name="Pontos de Sustentabilidade")
    nivel = models.PositiveIntegerField(default=1, verbose_name="Nível")
    experiencia = models.PositiveIntegerField(default=0, verbose_name="Experiência")
    
    # Métricas
    calculos_realizados = models.PositiveIntegerField(default=0, verbose_name="Cálculos Realizados")
    meta_reducao_anual = models.FloatField(default=0.0, verbose_name="Meta de Redução Anual (toneladas CO2)")
    
    # Configurações do usuário
    notificacoes_email = models.BooleanField(default=True, verbose_name="Receber notificações por email")
    publico = models.BooleanField(default=False, verbose_name="Perfil público")
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Usuário"
        verbose_name_plural = "Usuários"

    def __str__(self):
        return self.username
    
    def get_nivel_nome(self):
        """Retorna o nome do nível baseado na experiência"""
        niveis = {
            1: "Iniciante Verde",
            2: "Eco-Consciente", 
            3: "Sustentável",
            4: "Eco-Warrior",
            5: "Guardião Verde",
            6: "Mestre Sustentável",
            7: "Eco-Legend"
        }
        return niveis.get(self.nivel, "Eco-Master")
    
    def experiencia_para_proximo_nivel(self):
        """Calcula experiência necessária para o próximo nível"""
        experiencia_necessaria = self.nivel * 1000
        return max(0, experiencia_necessaria - self.experiencia)
    
    def percentual_nivel_atual(self):
        """Percentual de progresso no nível atual"""
        if self.nivel == 1:
            base_anterior = 0
        else:
            base_anterior = (self.nivel - 1) * 1000
        
        experiencia_nivel = self.nivel * 1000
        experiencia_atual = self.experiencia - base_anterior
        experiencia_total_nivel = experiencia_nivel - base_anterior
        
        return min(100, (experiencia_atual / experiencia_total_nivel) * 100)
    
    def adicionar_experiencia(self, pontos):
        """Adiciona experiência e verifica se subiu de nível"""
        self.experiencia += pontos
        self.pontos_sustentabilidade += pontos
        
        # Verifica se subiu de nível
        nivel_anterior = self.nivel
        while self.experiencia >= self.nivel * 1000 and self.nivel < 7:
            self.nivel += 1
        
        self.save()
        return self.nivel > nivel_anterior  # Retorna True se subiu de nível
    
    @property
    def emblemas(self):
        """Retorna os emblemas conquistados pelo usuário"""
        return self.emblemas_conquistados.select_related('emblema')
    
    def get_nivel_display(self):
        """Retorna o nome do nível formatado"""
        return self.get_nivel_nome()
    
    def porcentagem_nivel(self):
        """Retorna o percentual do nível atual"""
        return self.percentual_nivel_atual()


class Emblema(models.Model):
    """Emblemas para gamificação"""
    
    TIPOS_EMBLEMA = [
        ('reducao', 'Redução de Pegada'),
        ('frequencia', 'Frequência de Uso'),
        ('melhoria', 'Melhoria Contínua'),
        ('especial', 'Especial'),
        ('sazonais', 'Sazonais'),
    ]
    
    RARIDADES = [
        ('bronze', 'Bronze'),
        ('prata', 'Prata'),
        ('ouro', 'Ouro'),
        ('platina', 'Platina'),
        ('diamante', 'Diamante'),
    ]
    
    nome = models.CharField(max_length=100, verbose_name="Nome do Emblema")
    descricao = models.TextField(verbose_name="Descrição")
    icone = models.CharField(max_length=50, default="fas fa-medal", verbose_name="Ícone (FontAwesome)")
    cor = models.CharField(max_length=7, default="#4CAF50", verbose_name="Cor")
    tipo = models.CharField(max_length=20, choices=TIPOS_EMBLEMA, verbose_name="Tipo")
    raridade = models.CharField(max_length=20, choices=RARIDADES, default='bronze', verbose_name="Raridade")
    
    # Critérios para obter o emblema
    criterio_valor = models.FloatField(verbose_name="Valor do Critério")
    criterio_tipo = models.CharField(max_length=50, verbose_name="Tipo de Critério")
    
    pontos_experiencia = models.PositiveIntegerField(default=50, verbose_name="Experiência Concedida")
    ativo = models.BooleanField(default=True, verbose_name="Ativo")
    
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Emblema"
        verbose_name_plural = "Emblemas"
        ordering = ['raridade', 'nome']

    def __str__(self):
        return f"{self.nome} ({self.get_raridade_display()})"


class UsuarioEmblema(models.Model):
    """Emblemas conquistados pelos usuários"""
    
    usuario = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='emblemas_conquistados')
    emblema = models.ForeignKey(Emblema, on_delete=models.CASCADE)
    data_conquista = models.DateTimeField(auto_now_add=True)
    notificado = models.BooleanField(default=False, verbose_name="Usuário foi notificado")

    class Meta:
        unique_together = ['usuario', 'emblema']
        verbose_name = "Emblema do Usuário"
        verbose_name_plural = "Emblemas dos Usuários"
        ordering = ['-data_conquista']

    def __str__(self):
        return f"{self.usuario.username} - {self.emblema.nome}"


class MetricasUsuario(models.Model):
    """Métricas e estatísticas do usuário"""
    
    usuario = models.OneToOneField(CustomUser, on_delete=models.CASCADE, related_name='metricas')
    
    # Estatísticas gerais
    primeira_calculadora = models.DateTimeField(null=True, blank=True)
    ultima_calculadora = models.DateTimeField(null=True, blank=True)
    total_calculos = models.PositiveIntegerField(default=0)
    
    # Métricas de pegada de carbono
    menor_pegada_registrada = models.FloatField(null=True, blank=True)
    maior_pegada_registrada = models.FloatField(null=True, blank=True)
    media_pegada_mensal = models.FloatField(default=0.0)
    
    # Estatísticas de melhoria
    reducao_total_alcancada = models.FloatField(default=0.0)
    melhor_mes_reducao = models.CharField(max_length=7, blank=True)  # YYYY-MM
    sequencia_melhorias = models.PositiveIntegerField(default=0)  # Sequência de melhorias consecutivas
    
    # Engajamento
    dias_consecutivos_ativo = models.PositiveIntegerField(default=0)
    maior_sequencia_ativa = models.PositiveIntegerField(default=0)
    ultima_atividade = models.DateTimeField(auto_now=True)
    
    # Dados para gráficos (JSON)
    historico_mensal = models.JSONField(default=dict, blank=True)  # {YYYY-MM: valor_pegada}
    metas_atingidas = models.JSONField(default=list, blank=True)   # [{"mes": "YYYY-MM", "meta": valor, "real": valor}]

    class Meta:
        verbose_name = "Métricas do Usuário"
        verbose_name_plural = "Métricas dos Usuários"

    def __str__(self):
        return f"Métricas de {self.usuario.username}"
    
    def atualizar_metricas(self, novo_calculo):
        """Atualiza métricas com base em novo cálculo"""
        agora = timezone.now()
        
        # Atualiza contadores
        self.total_calculos += 1
        self.ultima_calculadora = agora
        
        if not self.primeira_calculadora:
            self.primeira_calculadora = agora
        
        # Atualiza pegada registrada
        pegada_total = novo_calculo.co2_total_ano
        
        if not self.menor_pegada_registrada or pegada_total < self.menor_pegada_registrada:
            self.menor_pegada_registrada = pegada_total
        
        if not self.maior_pegada_registrada or pegada_total > self.maior_pegada_registrada:
            self.maior_pegada_registrada = pegada_total
        
        # Atualiza histórico mensal
        mes_atual = agora.strftime('%Y-%m')
        if not self.historico_mensal:
            self.historico_mensal = {}
        
        self.historico_mensal[mes_atual] = float(pegada_total)
        
        # Calcula média mensal
        valores = list(self.historico_mensal.values())
        self.media_pegada_mensal = sum(valores) / len(valores)
        
        self.save()
    
    def calcular_progresso_meta(self):
        """Calcula progresso em relação à meta anual"""
        if not self.usuario.meta_reducao_anual:
            return None
        
        # Busca último cálculo
        ultimo_calculo = self.usuario.calculos_carbono.last() if hasattr(self.usuario, 'calculos_carbono') else None
        if not ultimo_calculo:
            return None
        
        pegada_atual = ultimo_calculo.co2_total_ano
        meta_pegada = pegada_atual - self.usuario.meta_reducao_anual
        
        if pegada_atual <= meta_pegada:
            return 100  # Meta atingida
        
        # Calcula percentual de progresso
        reducao_necessaria = self.usuario.meta_reducao_anual
        if self.menor_pegada_registrada:
            reducao_alcancada = self.maior_pegada_registrada - pegada_atual
            return min(100, (reducao_alcancada / reducao_necessaria) * 100)
        
        return 0


class AcessibilidadeUsuario(models.Model):
    """Configurações de acessibilidade do usuário"""
    
    TAMANHOS_FONTE = [
        ('normal', 'Normal'),
        ('large', 'Grande'),
        ('x-large', 'Extra Grande'),
    ]
    
    TEMAS = [
        ('light', 'Claro'),
        ('dark', 'Escuro'),
        ('high_contrast', 'Alto Contraste'),
    ]
    
    usuario = models.OneToOneField(CustomUser, on_delete=models.CASCADE, related_name='acessibilidade')
    
    # Configurações visuais
    tamanho_fonte = models.CharField(max_length=20, choices=TAMANHOS_FONTE, default='normal')
    tema = models.CharField(max_length=20, choices=TEMAS, default='light')
    alto_contraste = models.BooleanField(default=False)
    
    # Configurações de movimento e animação
    reducao_animacoes = models.BooleanField(default=False)
    
    # Configurações de navegação
    navegacao_teclado = models.BooleanField(default=False)
    
    # Preferências salvas como JSON para flexibilidade
    configuracoes_extras = models.JSONField(default=dict, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Configuração de Acessibilidade"
        verbose_name_plural = "Configurações de Acessibilidade"

    def __str__(self):
        return f"Acessibilidade - {self.usuario.username}"
    
    def aplicar_configuracoes(self):
        """Retorna CSS/classes para aplicar as configurações"""
        configuracoes = {
            'tema_classe': f'{self.tema}-theme',
            'fonte_classe': f'font-{self.tamanho_fonte}' if self.tamanho_fonte != 'normal' else '',
            'reducao_movimento': self.reducao_animacoes,
            'navegacao_teclado': self.navegacao_teclado,
        }
        
        if self.alto_contraste:
            configuracoes['tema_classe'] = 'high-contrast-theme'
        
        return configuracoes
