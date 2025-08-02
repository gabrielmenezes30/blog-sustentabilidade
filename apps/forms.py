from django import forms
from .models import CalculoPegadaCarbono

class CalculadoraPegadaCarbonoForm(forms.ModelForm):
    """Formulário para usuários anônimos - inclui nome e email"""
    class Meta:
        model = CalculoPegadaCarbono
        fields = [
            'usuario_nome', 'usuario_email',
            'km_carro_mes', 'km_moto_mes', 'km_onibus_mes',
            'voos_nacionais_ano', 'voos_internacionais_ano',
            'kwh_eletricidade_mes', 'gas_botijao_mes',
            'frequencia_carne_vermelha', 'frequencia_carne_branca', 'frequencia_laticinios',
            'kg_lixo_mes', 'roupas_novas_mes', 'produtos_eletronicos_ano'
        ]
        
        widgets = {
            'usuario_nome': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Seu nome'
            }),
            'usuario_email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'seu@email.com (opcional)'
            }),
            'km_carro_mes': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': '0',
                'min': '0',
                'step': '0.1'
            }),
            'km_moto_mes': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': '0',
                'min': '0',
                'step': '0.1'
            }),
            'km_onibus_mes': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': '0',
                'min': '0',
                'step': '0.1'
            }),
            'voos_nacionais_ano': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': '0',
                'min': '0'
            }),
            'voos_internacionais_ano': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': '0',
                'min': '0'
            }),
            'kwh_eletricidade_mes': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': '200',
                'min': '0',
                'step': '0.1'
            }),
            'gas_botijao_mes': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': '1',
                'min': '0',
                'step': '0.1'
            }),
            'frequencia_carne_vermelha': forms.Select(attrs={
                'class': 'form-select'
            }),
            'frequencia_carne_branca': forms.Select(attrs={
                'class': 'form-select'
            }),
            'frequencia_laticinios': forms.Select(attrs={
                'class': 'form-select'
            }),
            'kg_lixo_mes': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': '30',
                'min': '0',
                'step': '0.1'
            }),
            'roupas_novas_mes': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': '2',
                'min': '0'
            }),
            'produtos_eletronicos_ano': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': '1',
                'min': '0'
            }),
        }
        
        labels = {
            'usuario_nome': 'Nome',
            'usuario_email': 'Email (opcional)',
            'km_carro_mes': 'Quilômetros de carro por mês',
            'km_moto_mes': 'Quilômetros de moto por mês',
            'km_onibus_mes': 'Quilômetros de ônibus/transporte público por mês',
            'voos_nacionais_ano': 'Viagens aéreas nacionais por ano',
            'voos_internacionais_ano': 'Viagens aéreas internacionais por ano',
            'kwh_eletricidade_mes': 'Consumo de eletricidade (kWh/mês)',
            'gas_botijao_mes': 'Botijões de gás por mês',
            'frequencia_carne_vermelha': 'Frequência de consumo de carne vermelha',
            'frequencia_carne_branca': 'Frequência de consumo de frango/porco',
            'frequencia_laticinios': 'Frequência de consumo de laticínios',
            'kg_lixo_mes': 'Quilos de lixo gerados por mês',
            'roupas_novas_mes': 'Peças de roupa novas por mês',
            'produtos_eletronicos_ano': 'Produtos eletrônicos comprados por ano',
        }
        
        help_texts = {
            'km_carro_mes': 'Inclua trajetos de trabalho, lazer e outros',
            'kwh_eletricidade_mes': 'Verifique sua conta de luz',
            'gas_botijao_mes': 'Botijão de 13kg',
            'kg_lixo_mes': 'Dica: Um brasileiro gera, em média, 30 kg de lixo por mês',
            'roupas_novas_mes': 'Média de peças compradas',
            'produtos_eletronicos_ano': 'Celular, computador, TV, etc.',
        }


class CalculadoraPegadaCarbonoLogadoForm(forms.ModelForm):
    """Formulário para usuários logados - sem nome e email"""
    class Meta:
        model = CalculoPegadaCarbono
        fields = [
            'km_carro_mes', 'km_moto_mes', 'km_onibus_mes',
            'voos_nacionais_ano', 'voos_internacionais_ano',
            'kwh_eletricidade_mes', 'gas_botijao_mes',
            'frequencia_carne_vermelha', 'frequencia_carne_branca', 'frequencia_laticinios',
            'kg_lixo_mes', 'roupas_novas_mes', 'produtos_eletronicos_ano'
        ]
        
        widgets = {
            'km_carro_mes': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': '0',
                'min': '0',
                'step': '0.1'
            }),
            'km_moto_mes': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': '0',
                'min': '0',
                'step': '0.1'
            }),
            'km_onibus_mes': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': '0',
                'min': '0',
                'step': '0.1'
            }),
            'voos_nacionais_ano': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': '0',
                'min': '0'
            }),
            'voos_internacionais_ano': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': '0',
                'min': '0'
            }),
            'kwh_eletricidade_mes': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': '200',
                'min': '0',
                'step': '0.1'
            }),
            'gas_botijao_mes': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': '1',
                'min': '0',
                'step': '0.1'
            }),
            'tipo_dieta': forms.Select(attrs={'class': 'form-select'}),
            'roupas_novas_mes': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': '0',
                'min': '0'
            }),
            'produtos_eletronicos_ano': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': '0',
                'min': '0'
            }),
        }
        
        labels = {
            'km_carro_mes': 'Quilômetros de carro por mês',
            'km_moto_mes': 'Quilômetros de moto por mês',
            'km_onibus_mes': 'Quilômetros de ônibus/transporte público por mês',
            'voos_nacionais_ano': 'Viagens aéreas nacionais por ano',
            'voos_internacionais_ano': 'Viagens aéreas internacionais por ano',
            'kwh_eletricidade_mes': 'Consumo de eletricidade (kWh/mês)',
            'gas_botijao_mes': 'Botijões de gás por mês',
            'tipo_dieta': 'Tipo de dieta',
            'roupas_novas_mes': 'Peças de roupa novas por mês',
            'produtos_eletronicos_ano': 'Produtos eletrônicos comprados por ano',
        }
        
        help_texts = {
            'km_carro_mes': 'Inclua trajetos de trabalho, lazer e outros',
            'kwh_eletricidade_mes': 'Verifique sua conta de luz',
            'gas_botijao_mes': 'Botijão de 13kg',
            'roupas_novas_mes': 'Média de peças compradas',
            'produtos_eletronicos_ano': 'Celular, computador, TV, etc.',
        }
