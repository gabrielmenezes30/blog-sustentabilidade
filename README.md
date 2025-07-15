# EcoVida - Blog de Sustentabilidade 🌱

Um blog moderno e responsivo sobre sustentabilidade e ações sustentáveis, desenvolvido com Django.

## 🌿 Sobre o Projeto

O EcoVida é um blog dedicado a promover práticas sustentáveis e conscientização ambiental. O site oferece:

- **Posts informativos** sobre diversos temas de sustentabilidade
- **Dicas práticas** para adotar um estilo de vida mais sustentável
- **Categorias organizadas** para fácil navegação
- **Sistema de comentários** para engajamento da comunidade
- **Interface moderna e responsiva**

## 🚀 Funcionalidades

### Para Visitantes
- Visualizar posts e dicas sustentáveis
- Buscar conteúdo por palavra-chave
- Filtrar por categoria e dificuldade
- Comentar em posts
- Compartilhar conteúdo nas redes sociais
- Design responsivo para todos os dispositivos

### Para Administradores
- Painel administrativo completo
- Gerenciamento de posts, categorias e dicas
- Moderação de comentários
- Estatísticas de visualização
- Editor rico para conteúdo

## 🛠️ Tecnologias Utilizadas

- **Backend**: Django 5.2
- **Frontend**: Bootstrap 5, HTML5, CSS3, JavaScript
- **Banco de Dados**: SQLite (desenvolvimento)
- **Ícones**: Font Awesome
- **Fontes**: Google Fonts (Inter)

## 📋 Pré-requisitos

- Python 3.8+
- pip (gerenciador de pacotes Python)

## ⚙️ Instalação e Configuração

### 1. Clone o repositório (se aplicável) ou use os arquivos existentes

### 2. Crie e ative o ambiente virtual
```bash
python -m venv venv

# Windows
.\\venv\\Scripts\\Activate.ps1

# Linux/Mac
source venv/bin/activate
```

### 3. Instale as dependências
```bash
pip install -r requirements.txt
```

### 4. Execute as migrações
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Crie um superusuário
```bash
python manage.py createsuperuser
```

### 6. (Opcional) Popule com dados de exemplo
```bash
python populate_db.py
```

### 7. Execute o servidor de desenvolvimento
```bash
python manage.py runserver
```

### 8. Acesse o blog
- **Site**: http://127.0.0.1:8000/
- **Admin**: http://127.0.0.1:8000/admin/

## 📁 Estrutura do Projeto

```
blog/
├── blog/                          # App principal
│   ├── models.py                  # Modelos de dados
│   ├── views.py                   # Views/controladores
│   ├── urls.py                    # URLs do app
│   ├── admin.py                   # Configuração do admin
│   └── forms.py                   # Formulários
├── sustentabilidade_blog/         # Configurações do projeto
│   ├── settings.py                # Configurações Django
│   └── urls.py                    # URLs principais
├── templates/blog/                # Templates HTML
│   ├── base.html                  # Template base
│   ├── home.html                  # Página inicial
│   ├── lista_posts.html           # Lista de posts
│   ├── detalhe_post.html          # Detalhe do post
│   ├── dicas_sustentaveis.html    # Dicas sustentáveis
│   ├── lista_categorias.html      # Lista de categorias
│   └── sobre.html                 # Página sobre
├── static/                        # Arquivos estáticos
│   ├── css/style.css              # Estilos personalizados
│   └── js/main.js                 # JavaScript customizado
├── media/                         # Uploads de mídia
├── requirements.txt               # Dependências Python
└── populate_db.py                 # Script para dados de exemplo
```

## 📊 Modelos de Dados

### Categoria
- Nome, slug, descrição
- Cor personalizada para identificação visual
- Relacionamento com posts e dicas

### Post
- Título, slug, resumo, conteúdo
- Autor, categoria, imagem de destaque
- Status (rascunho/publicado)
- Contador de visualizações
- Flag de destaque

### DicaSustentavel
- Título, descrição
- Nível de dificuldade (fácil/médio/difícil)
- Tempo estimado
- Impacto ambiental
- Categoria relacionada

### Comentario
- Nome, email, conteúdo
- Moderação (ativo/inativo)
- Relacionamento com posts

## 🎨 Características do Design

- **Paleta de cores verde**: Reflete sustentabilidade
- **Layout responsivo**: Funciona em desktop, tablet e mobile
- **Tipografia moderna**: Fonte Inter para melhor legibilidade
- **Ícones intuitivos**: Font Awesome para melhor UX
- **Animações suaves**: Transições CSS para interações fluidas

## 🌱 Temas Abordados

1. **Energia Renovável**: Solar, eólica, hidrelétrica
2. **Reciclagem**: Separação, reutilização, compostagem
3. **Alimentação Sustentável**: Orgânicos, agricultura local
4. **Transporte Verde**: Bicicleta, transporte público, carros elétricos
5. **Casa Ecológica**: Eficiência energética, materiais sustentáveis
6. **Zero Waste**: Redução de resíduos, economia circular

## 🔧 Customização

### Adicionando novas categorias
1. Acesse o admin Django
2. Vá para Categorias
3. Adicione nome, descrição e escolha uma cor

### Criando novos posts
1. No admin, acesse Posts
2. Preencha título, resumo e conteúdo
3. Selecione categoria e autor
4. Defina se é destaque
5. Publique quando pronto

### Personalizando cores e estilos
Edite o arquivo `static/css/style.css` para ajustar:
- Cores do tema
- Tipografia
- Espaçamentos
- Animações

## 📱 Responsividade

O blog é totalmente responsivo e funciona perfeitamente em:
- 📱 **Mobile**: 320px+
- 📱 **Tablet**: 768px+
- 💻 **Desktop**: 1024px+
- 🖥️ **Large screens**: 1200px+

## 🔒 Segurança

- Proteção CSRF em formulários
- Validação de dados de entrada
- Sanitização de conteúdo
- Proteção contra SQL injection (Django ORM)

## 🚀 Deploy em Produção

Para deploy em produção, considere:

1. **Configurações de segurança**:
   - DEBUG = False
   - SECRET_KEY segura
   - ALLOWED_HOSTS configurado

2. **Banco de dados**:
   - PostgreSQL ou MySQL
   - Backup automático

3. **Arquivos estáticos**:
   - Servir via CDN ou servidor web
   - Configurar STATIC_ROOT

4. **Servidor**:
   - Gunicorn + Nginx
   - SSL/HTTPS
   - Monitoramento

## 🤝 Contribuições

Contribuições são bem-vindas! Para contribuir:

1. Faça um fork do projeto
2. Crie uma branch para sua feature
3. Commit suas mudanças
4. Push para a branch
5. Abra um Pull Request

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo `LICENSE` para mais detalhes.

## 📧 Contato

Para dúvidas ou sugestões, entre em contato:
- Email: contato@ecovida.com
- GitHub: [Seu perfil GitHub]

---

Feito com 💚 para um planeta mais sustentável! 🌍
