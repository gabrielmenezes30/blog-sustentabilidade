from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import authenticate
from .models import CustomUser

class CustomUserCreationForm(UserCreationForm):
    """Formulário de cadastro personalizado"""
    
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'seu@email.com'
        })
    )
    first_name = forms.CharField(
        max_length=150,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Seu nome'
        })
    )
    last_name = forms.CharField(
        max_length=150,
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Seu sobrenome'
        })
    )
    
    class Meta:
        model = CustomUser
        fields = ('username', 'first_name', 'last_name', 'email', 'password1', 'password2')
        
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Nome de usuário'
        })
        self.fields['password1'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Senha'
        })
        self.fields['password2'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Confirme a senha'
        })
    
    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        user.first_name = self.cleaned_data['first_name']
        user.last_name = self.cleaned_data['last_name']
        
        if commit:
            user.save()
            # Criar métricas iniciais
            from .models import MetricasUsuario
            MetricasUsuario.objects.create(usuario=user)
        
        return user


class CustomAuthenticationForm(AuthenticationForm):
    """Formulário de login personalizado"""
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Nome de usuário ou email'
        })
        self.fields['password'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Senha'
        })


class PerfilForm(forms.ModelForm):
    """Formulário para edição do perfil"""
    
    class Meta:
        model = CustomUser
        fields = [
            'first_name', 'last_name', 'email', 'bio', 'avatar', 
            'data_nascimento', 'meta_reducao_anual', 'notificacoes_email', 'publico'
        ]
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'form-control'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'bio': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'avatar': forms.FileInput(attrs={'class': 'form-control', 'accept': 'image/*'}),
            'data_nascimento': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'meta_reducao_anual': forms.NumberInput(attrs={
                'class': 'form-control', 
                'step': '0.1',
                'placeholder': 'Ex: 2.5 toneladas de CO2'
            }),
            'notificacoes_email': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'publico': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }


class AcessibilidadeForm(forms.Form):
    """Formulário para configurações de acessibilidade"""
    
    TAMANHOS_FONTE = [
        ('normal', 'Normal'),
        ('medio', 'Médio'),
        ('grande', 'Grande'),
        ('extra-grande', 'Extra Grande'),
    ]
    
    TEMAS = [
        ('normal', 'Tema Normal'),
        ('alto-contraste', 'Alto Contraste'),
        ('modo-escuro', 'Modo Escuro'),
        ('dislexia', 'Amigável para Dislexia'),
    ]
    
    tamanho_fonte = forms.ChoiceField(
        choices=TAMANHOS_FONTE,
        initial='normal',
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    
    tema = forms.ChoiceField(
        choices=TEMAS,
        initial='normal',
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    
    reducao_animacoes = forms.BooleanField(
        required=False,
        widget=forms.CheckboxInput(attrs={'class': 'form-check-input'})
    )
    
    navegacao_teclado = forms.BooleanField(
        required=False,
        widget=forms.CheckboxInput(attrs={'class': 'form-check-input'})
    )
    
    audio_descricao = forms.BooleanField(
        required=False,
        widget=forms.CheckboxInput(attrs={'class': 'form-check-input'})
    )
    
    leitura_tela = forms.BooleanField(
        required=False,
        widget=forms.CheckboxInput(attrs={'class': 'form-check-input'})
    )
    
    def save_preferences(self, user):
        """Salva as preferências no usuário"""
        preferences = {
            'tamanho_fonte': self.cleaned_data['tamanho_fonte'],
            'tema': self.cleaned_data['tema'],
            'reducao_animacoes': self.cleaned_data['reducao_animacoes'],
            'navegacao_teclado': self.cleaned_data['navegacao_teclado'],
            'audio_descricao': self.cleaned_data['audio_descricao'],
            'leitura_tela': self.cleaned_data['leitura_tela'],
        }
        
        user.preferencias_acessibilidade = preferences
        user.save()
        return preferences
