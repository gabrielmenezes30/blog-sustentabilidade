import os
import django
from django.conf import settings

# Configure Django settings
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'sustentabilidade_blog.settings')
django.setup()

from django.contrib.auth import get_user_model
from blog.models import Categoria, Post, DicaSustentavel
from django.utils import timezone
from django.utils.text import slugify

User = get_user_model()  # Usa o modelo CustomUser

def create_sample_data():
    # Criar categorias
    categorias_data = [
        {
            'nome': 'Energia Renovável',
            'descricao': 'Artigos sobre energia solar, eólica e outras fontes limpas',
            'cor': '#ffb400',
        },
        {
            'nome': 'Reciclagem',
            'descricao': 'Dicas e informações sobre reciclagem e reutilização',
            'cor': '#28a745',
        },
        {
            'nome': 'Alimentação Sustentável',
            'descricao': 'Guias sobre alimentação orgânica e consumo consciente',
            'cor': '#17a2b8',
        },
        {
            'nome': 'Transporte Verde',
            'descricao': 'Alternativas de mobilidade sustentável',
            'cor': '#6f42c1',
        },
        {
            'nome': 'Casa Ecológica',
            'descricao': 'Dicas para tornar sua casa mais sustentável',
            'cor': '#fd7e14',
        },
        {
            'nome': 'Zero Waste',
            'descricao': 'Movimento para redução de resíduos',
            'cor': '#20c997',
        }
    ]

    categorias = []
    for cat_data in categorias_data:
        categoria, created = Categoria.objects.get_or_create(
            nome=cat_data['nome'],
            defaults={
                'slug': slugify(cat_data['nome']),
                'descricao': cat_data['descricao'],
                'cor': cat_data['cor']
            }
        )
        categorias.append(categoria)
        if created:
            print(f"Categoria criada: {categoria.nome}")

    # Criar usuário autor se não existir
    autor, created = User.objects.get_or_create(
        username='eco_writer',
        defaults={
            'first_name': 'Eco',
            'last_name': 'Writer',
            'email': 'writer@ecovida.com'
        }
    )
    if created:
        print(f"Usuário criado: {autor.username}")

    # Criar posts de exemplo
    posts_data = [
        {
            'titulo': 'Como Instalar Painéis Solares em Casa: Guia Completo',
            'categoria': categorias[0],  # Energia Renovável
            'resumo': 'Descubra como implementar energia solar em sua residência de forma econômica e sustentável.',
            'conteudo': '''A energia solar tem se tornado cada vez mais acessível para residências brasileiras. Neste guia completo, você aprenderá todos os passos necessários para instalar painéis solares em sua casa.

**Por que escolher energia solar?**

A energia solar oferece diversos benefícios:
- Redução significativa na conta de luz
- Energia limpa e renovável
- Valorização do imóvel
- Baixa manutenção
- Vida útil de 25+ anos

**Planejamento da instalação**

Antes de instalar, é importante:
1. Avaliar o consumo energético da casa
2. Verificar a orientação e inclinação do telhado
3. Calcular o espaço disponível
4. Solicitar orçamentos de empresas certificadas

**Custos e financiamento**

O investimento inicial pode parecer alto, mas existem várias opções de financiamento disponíveis. O retorno do investimento geralmente ocorre entre 4 a 7 anos.

**Conclusão**

A energia solar é uma excelente opção para quem quer reduzir custos e contribuir para um planeta mais sustentável. Com planejamento adequado, a instalação pode trazer benefícios por décadas.''',
            'destaque': True
        },
        {
            'titulo': '10 Dicas Simples para Começar a Reciclar em Casa',
            'categoria': categorias[1],  # Reciclagem
            'resumo': 'Aprenda a implementar a reciclagem em casa com dicas práticas e fáceis de seguir.',
            'conteudo': '''A reciclagem é uma das formas mais simples de contribuir para o meio ambiente. Aqui estão 10 dicas para começar hoje mesmo:

1. **Separe o lixo corretamente** - Use recipientes diferentes para plástico, papel, vidro e orgânico
2. **Lave embalagens** - Retire restos de comida antes de descartar
3. **Reutilize potes** - Vidros e plásticos podem ter nova vida
4. **Compostagem** - Transforme restos orgânicos em adubo
5. **Descarte eletrônicos corretamente** - Procure pontos de coleta especializados

Cada pequena ação faz diferença para o planeta!''',
            'destaque': True
        },
        {
            'titulo': 'Alimentação Orgânica: Benefícios para Você e o Planeta',
            'categoria': categorias[2],  # Alimentação Sustentável
            'resumo': 'Entenda como a alimentação orgânica pode melhorar sua saúde e proteger o meio ambiente.',
            'conteudo': '''A alimentação orgânica vai muito além de uma tendência - é uma escolha consciente que beneficia nossa saúde e o planeta.

**O que são alimentos orgânicos?**

Alimentos orgânicos são produzidos sem:
- Pesticidas sintéticos
- Fertilizantes químicos
- Hormônios artificiais
- Antibióticos

**Benefícios para a saúde:**
- Menos exposição a químicos
- Maior concentração de nutrientes
- Melhor sabor
- Ausência de OGMs

**Benefícios ambientais:**
- Solo mais saudável
- Menos poluição da água
- Biodiversidade preservada
- Redução de gases do efeito estufa

**Como começar:**
1. Comece com alguns itens básicos
2. Procure feiras locais
3. Considere uma horta caseira
4. Priorize frutas e verduras orgânicas''',
            'destaque': False
        },
        {
            'titulo': 'Bicicleta como Meio de Transporte: Vantagens e Dicas',
            'categoria': categorias[3],  # Transporte Verde
            'resumo': 'Descubra como a bicicleta pode ser uma alternativa sustentável e saudável para seus deslocamentos.',
            'conteudo': '''A bicicleta é um dos meios de transporte mais sustentáveis disponíveis. Além de não emitir poluentes, oferece benefícios para a saúde e economia.

**Vantagens da bicicleta:**
- Zero emissão de poluentes
- Exercício físico regular
- Economia significativa
- Mobilidade urbana eficiente
- Redução do trânsito

**Dicas para ciclistas urbanos:**
1. Use sempre capacete e equipamentos de segurança
2. Respeite as leis de trânsito
3. Use ciclovias sempre que possível
4. Mantenha a bicicleta em bom estado
5. Invista em acessórios como luzes e buzina

**Superando obstáculos:**
- Chuva: use capas impermeáveis
- Distância: considere bicicletas elétricas
- Segurança: estude rotas mais seguras
- Suor: leve roupas para trocar no trabalho''',
            'destaque': False
        },
        {
            'titulo': 'Casa Sustentável: Transforme Seu Lar em um Espaço Eco-Friendly',
            'categoria': categorias[4],  # Casa Ecológica
            'resumo': 'Dicas práticas para tornar sua casa mais sustentável e eficiente energeticamente.',
            'conteudo': '''Transformar sua casa em um espaço sustentável não requer uma reforma completa. Pequenas mudanças podem fazer uma grande diferença.

**Eficiência energética:**
- Substitua lâmpadas por LED
- Use aparelhos com selo Procel
- Isole bem portas e janelas
- Instale sensores de movimento

**Economia de água:**
- Repare vazamentos imediatamente
- Instale dispositivos economizadores
- Reutilize água da chuva
- Use plantas nativas no jardim

**Materiais sustentáveis:**
- Móveis de madeira certificada
- Tintas ecológicas
- Materiais reciclados
- Produtos de limpeza naturais

**Gestão de resíduos:**
- Composteira doméstica
- Separação correta do lixo
- Redução do uso de descartáveis
- Reutilização criativa de materiais''',
            'destaque': True
        }
    ]

    for post_data in posts_data:
        post, created = Post.objects.get_or_create(
            titulo=post_data['titulo'],
            defaults={
                'slug': slugify(post_data['titulo']),
                'autor': autor,
                'categoria': post_data['categoria'],
                'resumo': post_data['resumo'],
                'conteudo': post_data['conteudo'],
                'status': 'publicado',
                'data_publicacao': timezone.now(),
                'destaque': post_data['destaque'],
                'visualizacoes': 150
            }
        )
        if created:
            print(f"Post criado: {post.titulo}")

    # Criar dicas sustentáveis
    dicas_data = [
        {
            'titulo': 'Troque lâmpadas por LED',
            'categoria': categorias[4],  # Casa Ecológica
            'descricao': 'Substitua todas as lâmpadas incandescentes por LED. Elas consomem até 80% menos energia e duram muito mais tempo.',
            'dificuldade': 'facil',
            'tempo_estimado': '15 minutos',
            'impacto_ambiental': 'Reduz significativamente o consumo de energia elétrica e diminui a necessidade de troca frequente de lâmpadas, gerando menos resíduo.'
        },
        {
            'titulo': 'Faça compostagem doméstica',
            'categoria': categorias[1],  # Reciclagem
            'descricao': 'Crie uma composteira em casa para transformar restos orgânicos em adubo natural. Use cascas de frutas, verduras e restos de comida.',
            'dificuldade': 'medio',
            'tempo_estimado': '1 hora para montar',
            'impacto_ambiental': 'Reduz o lixo orgânico enviado para aterros, diminui a produção de metano e cria adubo natural sem químicos.'
        },
        {
            'titulo': 'Use sacolas reutilizáveis',
            'categoria': categorias[5],  # Zero Waste
            'descricao': 'Substitua sacolas plásticas por sacolas de tecido ou materiais reutilizáveis. Mantenha sempre uma na bolsa ou no carro.',
            'dificuldade': 'facil',
            'tempo_estimado': '2 minutos',
            'impacto_ambiental': 'Evita o uso de milhares de sacolas plásticas que demoram centenas de anos para se degradar no meio ambiente.'
        },
        {
            'titulo': 'Cultive uma horta caseira',
            'categoria': categorias[2],  # Alimentação Sustentável
            'descricao': 'Plante temperos e vegetais em casa, mesmo em pequenos espaços. Use vasos, jardineiras ou um cantinho do quintal.',
            'dificuldade': 'medio',
            'tempo_estimado': '2 horas',
            'impacto_ambiental': 'Reduz a necessidade de transporte de alimentos, elimina embalagens e oferece alimentos frescos sem agrotóxicos.'
        },
        {
            'titulo': 'Economize água no banho',
            'categoria': categorias[4],  # Casa Ecológica
            'descricao': 'Reduza o tempo de banho para 5 minutos e feche o chuveiro enquanto se ensaboa. Use um timer para controlar o tempo.',
            'dificuldade': 'facil',
            'tempo_estimado': '5 minutos',
            'impacto_ambiental': 'Economiza milhares de litros de água por ano e reduz o consumo de energia para aquecer a água.'
        },
        {
            'titulo': 'Use transporte público ou bicicleta',
            'categoria': categorias[3],  # Transporte Verde
            'descricao': 'Substitua o carro por transporte público, bicicleta ou caminhada sempre que possível, especialmente para trajetos curtos.',
            'dificuldade': 'medio',
            'tempo_estimado': 'Varia por trajeto',
            'impacto_ambiental': 'Reduz drasticamente a emissão de CO2 e outros poluentes, além de diminuir o trânsito nas cidades.'
        },
        {
            'titulo': 'Desconecte aparelhos da tomada',
            'categoria': categorias[0],  # Energia Renovável
            'descricao': 'Retire da tomada aparelhos eletrônicos que não estão sendo usados. Muitos consomem energia mesmo em standby.',
            'dificuldade': 'facil',
            'tempo_estimado': '1 minuto',
            'impacto_ambiental': 'Reduz o consumo fantasma de energia, que pode representar até 12% da conta de luz.'
        },
        {
            'titulo': 'Reaproveite água da chuva',
            'categoria': categorias[4],  # Casa Ecológica
            'descricao': 'Instale um sistema simples para coletar água da chuva e use para regar plantas ou lavar áreas externas.',
            'dificuldade': 'dificil',
            'tempo_estimado': '4 horas',
            'impacto_ambiental': 'Reduz o consumo de água tratada e aproveita um recurso natural renovável.'
        }
    ]

    for dica_data in dicas_data:
        dica, created = DicaSustentavel.objects.get_or_create(
            titulo=dica_data['titulo'],
            defaults=dica_data
        )
        if created:
            print(f"Dica criada: {dica.titulo}")

    print("\nDados de exemplo criados com sucesso!")
    print("Você pode acessar o admin em: http://127.0.0.1:8000/admin/")
    print("Usuário: admin")
    print("Senha: admin")

if __name__ == '__main__':
    create_sample_data()
