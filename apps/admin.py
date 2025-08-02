from django.contrib import admin
from django.utils.html import format_html
from .models import CalculoPegadaCarbono, DicaReducaoCarbono

@admin.register(CalculoPegadaCarbono)
class CalculoPegadaCarbonoAdmin(admin.ModelAdmin):
    list_display = [
        'usuario_nome', 'data_calculo', 'pegada_total_mensal', 
        'pegada_total_anual', 'classificacao_pegada'
    ]
    list_filter = ['data_calculo', 'frequencia_carne_vermelha']
    search_fields = ['usuario_nome', 'usuario_email']
    readonly_fields = [
        'pegada_transporte', 'pegada_energia', 'pegada_alimentacao', 
        'pegada_consumo', 'pegada_residuos', 'pegada_total_mensal', 'pegada_total_anual'
    ]
    date_hierarchy = 'data_calculo'
    ordering = ['-data_calculo']
    
    fieldsets = (
        ('Informações do Usuário', {
            'fields': ('usuario_nome', 'usuario_email', 'data_calculo')
        }),
        ('Transporte', {
            'fields': (
                'km_carro_mes', 'km_moto_mes', 'km_onibus_mes',
                'voos_nacionais_ano', 'voos_internacionais_ano'
            ),
            'classes': ('collapse',)
        }),
        ('Energia Doméstica', {
            'fields': ('kwh_eletricidade_mes', 'gas_botijao_mes'),
            'classes': ('collapse',)
        }),
        ('Alimentação e Consumo', {
            'fields': (
                'frequencia_carne_vermelha', 'frequencia_carne_branca', 'frequencia_laticinios',
                'kg_lixo_mes', 'roupas_novas_mes', 'produtos_eletronicos_ano'
            ),
            'classes': ('collapse',)
        }),
        ('Resultados Calculados', {
            'fields': (
                'pegada_transporte', 'pegada_energia', 'pegada_alimentacao',
                'pegada_consumo', 'pegada_residuos', 'pegada_total_mensal', 'pegada_total_anual'
            ),
            'classes': ('collapse',)
        })
    )
    
    def classificacao_pegada(self, obj):
        if obj.pegada_total_anual < 1500:
            cor = 'green'
            classificacao = 'Baixa'
        elif obj.pegada_total_anual < 3000:
            cor = 'orange'
            classificacao = 'Média'
        else:
            cor = 'red'
            classificacao = 'Alta'
        
        return format_html(
            '<span style="color: {}; font-weight: bold;">{}</span>',
            cor, classificacao
        )
    classificacao_pegada.short_description = 'Classificação'

@admin.register(DicaReducaoCarbono)
class DicaReducaoCarbonoAdmin(admin.ModelAdmin):
    list_display = ['titulo', 'categoria', 'prioridade', 'dificuldade', 'get_reducao_formatada', 'ativa']
    list_filter = ['categoria', 'prioridade', 'dificuldade', 'ativa']
    list_editable = ['ativa']
    search_fields = ['titulo', 'descricao']
    ordering = ['categoria', '-prioridade', 'titulo']
    
    fieldsets = (
        ('Informações Básicas', {
            'fields': ('titulo', 'categoria', 'prioridade', 'dificuldade')
        }),
        ('Conteúdo', {
            'fields': ('descricao', 'reducao_estimada_kg_ano')
        }),
        ('Configurações', {
            'fields': ('ativa',)
        })
    )
    
    def get_reducao_formatada(self, obj):
        return obj.get_reducao_formatada()
    get_reducao_formatada.short_description = 'Redução Estimada'
