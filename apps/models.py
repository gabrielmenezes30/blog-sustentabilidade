from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator
import json

class CalculoPegadaCarbono(models.Model):
    # Informações básicas
    usuario = models.ForeignKey(
        User, 
        on_delete=models.CASCADE, 
        null=True, 
        blank=True, 
        related_name='calculos_carbono',
        verbose_name="Usuário"
    )
    usuario_nome = models.CharField(max_length=100, verbose_name="Nome")
    usuario_email = models.EmailField(blank=True, verbose_name="Email (opcional)")
    data_calculo = models.DateTimeField(auto_now_add=True)
    
    # Transporte
    km_carro_mes = models.FloatField(
        default=0, 
        validators=[MinValueValidator(0)],
        verbose_name="Quilômetros de carro por mês"
    )
    km_moto_mes = models.FloatField(
        default=0, 
        validators=[MinValueValidator(0)],
        verbose_name="Quilômetros de moto por mês"
    )
    km_onibus_mes = models.FloatField(
        default=0, 
        validators=[MinValueValidator(0)],
        verbose_name="Quilômetros de ônibus por mês"
    )
    voos_nacionais_ano = models.IntegerField(
        default=0, 
        validators=[MinValueValidator(0)],
        verbose_name="Viagens aéreas nacionais por ano"
    )
    voos_internacionais_ano = models.IntegerField(
        default=0, 
        validators=[MinValueValidator(0)],
        verbose_name="Viagens aéreas internacionais por ano"
    )
    
    # Energia em casa
    kwh_eletricidade_mes = models.FloatField(
        default=0, 
        validators=[MinValueValidator(0)],
        verbose_name="Consumo de eletricidade (kWh/mês)"
    )
    gas_botijao_mes = models.FloatField(
        default=0, 
        validators=[MinValueValidator(0)],
        verbose_name="Botijões de gás por mês"
    )
    
    # Alimentação
    CHOICES_FREQUENCIA = [
        ('nunca', 'Nunca ou raramente'),
        ('pouco', '1-2 vezes/semana'),
        ('medio', '3-5 vezes/semana'),
        ('muito', 'Todos os dias'),
    ]
    frequencia_carne_vermelha = models.CharField(
        max_length=10, 
        choices=CHOICES_FREQUENCIA, 
        default='medio',
        verbose_name="Com que frequência você come carne vermelha?"
    )
    frequencia_carne_branca = models.CharField(
        max_length=10, 
        choices=CHOICES_FREQUENCIA, 
        default='medio',
        verbose_name="Com que frequência você come frango ou porco?"
    )
    frequencia_laticinios = models.CharField(
        max_length=10, 
        choices=CHOICES_FREQUENCIA, 
        default='medio',
        verbose_name="Com que frequência você consome laticínios (leite, queijo, iogurte)?"
    )
    
    # Consumo
    roupas_novas_mes = models.IntegerField(
        default=0, 
        validators=[MinValueValidator(0)],
        verbose_name="Peças de roupa novas por mês"
    )
    produtos_eletronicos_ano = models.IntegerField(
        default=0, 
        validators=[MinValueValidator(0)],
        verbose_name="Produtos eletrônicos comprados por ano"
    )
    
    # Resíduos
    kg_lixo_mes = models.FloatField(
        default=30, 
        validators=[MinValueValidator(0)],
        verbose_name="Quilos de lixo gerados por mês"
    )
    
    # Resultados calculados
    pegada_transporte = models.FloatField(default=0, verbose_name="Pegada do transporte (kg CO2)")
    pegada_energia = models.FloatField(default=0, verbose_name="Pegada da energia (kg CO2)")
    pegada_alimentacao = models.FloatField(default=0, verbose_name="Pegada da alimentação (kg CO2)")
    pegada_consumo = models.FloatField(default=0, verbose_name="Pegada do consumo (kg CO2)")
    pegada_residuos = models.FloatField(default=0, verbose_name="Pegada dos resíduos (kg CO2)")
    pegada_total_mensal = models.FloatField(default=0, verbose_name="Pegada total mensal (kg CO2)")
    pegada_total_anual = models.FloatField(default=0, verbose_name="Pegada total anual (kg CO2)")
    
    # Propriedades para compatibilidade com templates
    @property
    def co2_transporte_ano(self):
        return self.pegada_transporte * 12
    
    @property
    def co2_energia_ano(self):
        return self.pegada_energia * 12
    
    @property
    def co2_alimentacao_ano(self):
        return self.pegada_alimentacao * 12
    
    @property
    def co2_consumo_ano(self):
        return self.pegada_consumo * 12
    
    @property
    def co2_residuos_ano(self):
        return self.pegada_residuos * 12
    
    @property
    def total_co2_ano(self):
        return self.pegada_total_anual
    
    class Meta:
        verbose_name = "Cálculo de Pegada de Carbono"
        verbose_name_plural = "Cálculos de Pegada de Carbono"
        ordering = ['-data_calculo']
    
    def __str__(self):
        return f"{self.usuario_nome} - {self.data_calculo.strftime('%d/%m/%Y')}"
    
    def calcular_pegada(self):
        """Calcula a pegada de carbono baseada nos dados fornecidos"""
        
        # Fatores de emissão (kg CO2 equivalente)
        fatores = {
            'carro_km': 0.12,  # kg CO2 por km
            'moto_km': 0.07,   # kg CO2 por km
            'onibus_km': 0.04,  # kg CO2 por km
            'voo_nacional': 200,  # kg CO2 por viagem
            'voo_internacional': 800,  # kg CO2 por viagem
            'eletricidade_kwh': 0.227,  # kg CO2 por kWh (Brasil) - Carvalho et al. (2021)
            'gas_botijao': 45,  # kg CO2 por botijão
            'roupa_nova': 10,  # kg CO2 por peça
            'eletronico': 300,  # kg CO2 por produto
            'lixo_kg': 0.96,  # kg CO2 por kg de lixo (SOS Mata Atlântica)
        }
        
        # Emissões detalhadas de alimentação (kg CO2 por mês)
        emissoes_dieta = {
            'carne_vermelha': {'nunca': 5, 'pouco': 25, 'medio': 50, 'muito': 80},
            'carne_branca': {'nunca': 2, 'pouco': 10, 'medio': 20, 'muito': 30},
            'laticinios': {'nunca': 1, 'pouco': 8, 'medio': 15, 'muito': 25},
        }
        
        # Cálculo transporte (mensal)
        self.pegada_transporte = (
            (self.km_carro_mes * fatores['carro_km']) +
            (self.km_moto_mes * fatores['moto_km']) +
            (self.km_onibus_mes * fatores['onibus_km']) +
            (self.voos_nacionais_ano * fatores['voo_nacional'] / 12) +
            (self.voos_internacionais_ano * fatores['voo_internacional'] / 12)
        )
        
        # Cálculo energia (mensal)
        self.pegada_energia = (
            (self.kwh_eletricidade_mes * fatores['eletricidade_kwh']) +
            (self.gas_botijao_mes * fatores['gas_botijao'])
        )
        
        # Cálculo alimentação (mensal) - baseado na frequência de consumo
        pegada_alimentacao_mensal = (
            emissoes_dieta['carne_vermelha'][self.frequencia_carne_vermelha] +
            emissoes_dieta['carne_branca'][self.frequencia_carne_branca] +
            emissoes_dieta['laticinios'][self.frequencia_laticinios]
        )
        self.pegada_alimentacao = pegada_alimentacao_mensal
        
        # Cálculo consumo (mensal)
        self.pegada_consumo = (
            (self.roupas_novas_mes * fatores['roupa_nova']) +
            (self.produtos_eletronicos_ano * fatores['eletronico'] / 12)
        )
        
        # Cálculo resíduos (mensal)
        self.pegada_residuos = self.kg_lixo_mes * fatores['lixo_kg']
        
        # Total mensal e anual
        self.pegada_total_mensal = (
            self.pegada_transporte + 
            self.pegada_energia + 
            self.pegada_alimentacao + 
            self.pegada_consumo +
            self.pegada_residuos
        )
        self.pegada_total_anual = self.pegada_total_mensal * 12
        
        self.save()
        return self.pegada_total_mensal
    
    def save(self, *args, **kwargs):
        """Override save para calcular automaticamente"""
        if not self.pk:  # Apenas para novos registros
            super().save(*args, **kwargs)
            self.calcular_pegada()
        else:
            super().save(*args, **kwargs)
    
    def get_comparacao_media(self):
        """Compara com a média brasileira e mundial"""
        media_brasileira_anual = 2300  # kg CO2 por pessoa por ano
        media_mundial_anual = 4800     # kg CO2 por pessoa por ano
        
        percentual_brasil = (self.pegada_total_anual / media_brasileira_anual) * 100
        percentual_mundial = (self.pegada_total_anual / media_mundial_anual) * 100
        
        return {
            'brasil': {
                'media': media_brasileira_anual,
                'percentual': percentual_brasil,
                'diferenca': self.pegada_total_anual - media_brasileira_anual
            },
            'mundial': {
                'media': media_mundial_anual,
                'percentual': percentual_mundial,
                'diferenca': self.pegada_total_anual - media_mundial_anual
            }
        }
    
    def get_dicas_reducao(self):
        """Retorna dicas personalizadas baseadas no perfil"""
        dicas = []
        
        if self.pegada_transporte > 100:
            dicas.append({
                'categoria': 'Transporte',
                'dica': 'Use mais transporte público, bicicleta ou caminhe',
                'impacto': 'Pode reduzir até 50% da pegada de transporte'
            })
        
        if self.pegada_energia > 50:
            dicas.append({
                'categoria': 'Energia',
                'dica': 'Troque lâmpadas por LED e desligue aparelhos da tomada',
                'impacto': 'Economia de 10-20% no consumo elétrico'
            })
        
        if (self.frequencia_carne_vermelha in ['medio', 'muito'] or 
            self.frequencia_carne_branca in ['medio', 'muito']):
            dicas.append({
                'categoria': 'Alimentação',
                'dica': 'Reduza o consumo de carne ou tenha dias vegetarianos',
                'impacto': 'Pode reduzir 20-30% da pegada alimentar'
            })
        
        if self.pegada_consumo > 30:
            dicas.append({
                'categoria': 'Consumo',
                'dica': 'Compre apenas o necessário e opte por produtos usados',
                'impacto': 'Redução significativa na pegada de consumo'
            })
        
        return dicas

class DicaReducaoCarbono(models.Model):
    CATEGORIA_CHOICES = [
        ('transporte', 'Transporte'),
        ('energia', 'Energia'),
        ('alimentacao', 'Alimentação'),
        ('consumo', 'Consumo'),
        ('geral', 'Geral'),
    ]
    
    DIFICULDADE_CHOICES = [
        ('baixa', 'Baixa'),
        ('media', 'Média'),
        ('alta', 'Alta'),
    ]
    
    PRIORIDADE_CHOICES = [
        ('alta', 'Alta'),
        ('media', 'Média'),
        ('baixa', 'Baixa'),
    ]
    
    titulo = models.CharField(max_length=200)
    descricao = models.TextField()
    categoria = models.CharField(max_length=50, choices=CATEGORIA_CHOICES)
    reducao_estimada_kg_ano = models.FloatField(
        null=True, 
        blank=True,
        help_text="Redução estimada em kg CO2 por ano"
    )
    prioridade = models.CharField(max_length=10, choices=PRIORIDADE_CHOICES, default='media')
    dificuldade = models.CharField(max_length=10, choices=DIFICULDADE_CHOICES, default='media')
    ativa = models.BooleanField(default=True)
    data_criacao = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "Dica de Redução de Carbono"
        verbose_name_plural = "Dicas de Redução de Carbono"
        ordering = ['-prioridade', '-reducao_estimada_kg_ano']
    
    def __str__(self):
        return self.titulo
    
    def get_reducao_formatada(self):
        """Retorna a redução estimada formatada"""
        if self.reducao_estimada_kg_ano:
            return f"{self.reducao_estimada_kg_ano:.0f} kg CO₂/ano"
        return "Não informado"
