from django.core.management.base import BaseCommand
from blog.models import Categoria, Post, DicaSustentavel, Comentario
from datetime import datetime, timedelta
from django.utils.text import slugify
import random


class Command(BaseCommand):
    help = 'Populate database with sample blog data'

    def handle(self, *args, **options):
        # Criar categorias
        categorias_data = [
            {
                'nome': 'Energia Renovável',
                'slug': 'energia-renovavel',
                'descricao': 'Tudo sobre energia solar, eólica e outras fontes renováveis',
                'cor': '#28a745'
            },
            {
                'nome': 'Alimentação Sustentável',
                'slug': 'alimentacao-sustentavel',
                'descricao': 'Dicas para uma alimentação mais consciente e ecológica',
                'cor': '#fd7e14'
            },
            {
                'nome': 'Transporte Verde',
                'slug': 'transporte-verde',
                'descricao': 'Alternativas sustentáveis de transporte e mobilidade',
                'cor': '#20c997'
            },
            {
                'nome': 'Reciclagem',
                'slug': 'reciclagem',
                'descricao': 'Como reciclar corretamente e dar nova vida aos materiais',
                'cor': '#6f42c1'
            },
            {
                'nome': 'Economia de Água',
                'slug': 'economia-agua',
                'descricao': 'Técnicas para economizar água no dia a dia',
                'cor': '#0dcaf0'
            },
            {
                'nome': 'Vida Sustentável',
                'slug': 'vida-sustentavel',
                'descricao': 'Estilo de vida sustentável e mudanças de hábitos',
                'cor': '#198754'
            }
        ]

        categorias = []
        for cat_data in categorias_data:
            categoria, created = Categoria.objects.get_or_create(
                nome=cat_data['nome'],
                defaults=cat_data
            )
            categorias.append(categoria)
            if created:
                self.stdout.write(f'Categoria criada: {categoria.nome}')

        # Criar posts
        posts_data = [
            {
                'titulo': '10 Dicas para Economizar Energia em Casa',
                'categoria': categorias[0],
                'resumo': 'Descubra 10 dicas práticas para reduzir seu consumo energético e economizar na conta de luz.',
                'conteudo': '''
A economia de energia não é apenas boa para o meio ambiente, mas também para o seu bolso. Neste artigo, compartilho 10 dicas práticas que podem reduzir significativamente seu consumo energético.

## 1. Troque suas lâmpadas por LED

As lâmpadas LED consomem até 80% menos energia que as incandescentes e duram muito mais. É um investimento que se paga rapidamente.

## 2. Desligue aparelhos da tomada

Muitos aparelhos consomem energia mesmo em stand-by. Tire da tomada TVs, computadores e carregadores quando não estiver usando.

## 3. Use ventiladores ao invés de ar condicionado

Sempre que possível, prefira ventiladores. Se usar ar condicionado, mantenha em 24°C e use junto com ventiladores para circular o ar.

## 4. Aproveite a luz natural

Abra cortinas e janelas durante o dia. A luz natural é gratuita e ainda faz bem para o humor!

## 5. Configure seu computador para economizar energia

Use o modo de hibernação e configure o monitor para desligar automaticamente após alguns minutos.

Implementando essas dicas, você pode reduzir sua conta de luz em até 30%!
                '''
            },
            {
                'titulo': 'Como Criar uma Horta Urbana Sustentável',
                'categoria': categorias[1],
                'resumo': 'Aprenda a criar uma horta produtiva em casa, mesmo em espaços pequenos, com dicas práticas.',
                'conteudo': '''
Criar uma horta em casa é uma excelente forma de ter alimentos frescos e reduzir nossa pegada ambiental. Mesmo em espaços pequenos, é possível cultivar diversos tipos de plantas.

## Planejamento é tudo

Antes de começar, observe seu espaço. Quantas horas de sol ele recebe? Tem proteção contra ventos fortes? Essas informações são cruciais para escolher as plantas certas.

## Comece pequeno

Para iniciantes, recomendo começar com ervas como manjericão, salsinha e cebolinha. São fáceis de cultivar e crescem rapidamente.

## Compostagem caseira

Use restos de vegetais e frutas para fazer compostagem. É o adubo perfeito para sua horta e reduz o lixo orgânico da casa.

## Plantas companheiras

Algumas plantas se ajudam mutuamente. Por exemplo, manjericão plantado perto do tomate ajuda a repelir pragas naturalmente.

## Irrigação inteligente

Use garrafas PET furadas para criar um sistema de irrigação por gotejamento. Assim você economiza água e mantém as plantas sempre hidratadas.

Com dedicação e paciência, em poucos meses você terá uma horta produtiva e sustentável!
                '''
            },
            {
                'titulo': 'Transporte Sustentável: Alternativas para o Dia a Dia',
                'categoria': categorias[2],
                'resumo': 'Conheça alternativas sustentáveis de transporte que reduzem emissões e ainda fazem bem à saúde.',
                'conteudo': '''
O transporte é responsável por uma grande parte das emissões de CO2. Felizmente, existem várias alternativas sustentáveis para nos locomovermos no dia a dia.

## Bicicleta: a opção mais saudável

Andar de bicicleta não polui, faz bem para a saúde e ainda economiza dinheiro. Muitas cidades já têm ciclovias e sistemas de bike sharing.

## Transporte público

Ônibus, trens e metrôs transportam muitas pessoas ao mesmo tempo, reduzindo drasticamente as emissões por pessoa. É uma das opções mais sustentáveis.

## Carona solidária

Compartilhar o carro com colegas ou usar aplicativos de carona reduz o número de veículos nas ruas e divide os custos.

## Caminhada

Para distâncias curtas, nada melhor que uma boa caminhada. É grátis, sustentável e faz bem para a saúde.

## Carros elétricos e híbridos

Se você precisa de um carro, considere modelos elétricos ou híbridos. A tecnologia está cada vez mais acessível.

## Home office

Trabalhar de casa quando possível elimina completamente a necessidade de transporte e ainda melhora a qualidade de vida.

Cada pequena mudança conta para construirmos cidades mais sustentáveis!
                '''
            },
            {
                'titulo': 'Guia Completo de Reciclagem para Iniciantes',
                'categoria': categorias[3],
                'resumo': 'Aprenda a reciclar corretamente com este guia completo que ensina desde o básico até dicas avançadas.',
                'conteudo': '''
A reciclagem é uma das formas mais simples e eficazes de contribuir para um planeta mais sustentável. Vamos aprender como fazer isso corretamente.

## Conheça os símbolos

Cada tipo de material tem um símbolo específico. Aprenda a identificar os números e símbolos nos produtos para separá-los corretamente.

## Separação básica

Comece com três cestas: papel, plástico/metal e vidro. O lixo orgânico vai separado para compostagem.

## Limpeza dos materiais

Lave embalagens antes de descartar. Restos de comida podem contaminar outros materiais recicláveis.

## O que PODE ser reciclado:
- Papéis limpos e secos
- Embalagens plásticas 
- Latas de alumínio e aço
- Vidros sem quebra
- Embalagens cartonadas (Tetra Pak)

## O que NÃO pode:
- Papel higiênico usado
- Fraldas e absorventes
- Vidros quebrados ou espelhos
- Eletrônicos (precisam de descarte especial)

## Encontre pontos de coleta

Procure em sua cidade os pontos de coleta seletiva. Muitos supermercados também recebem materiais recicláveis.

Lembre-se: reduzir e reutilizar são ainda mais importantes que reciclar!
                '''
            },
            {
                'titulo': '7 Formas Criativas de Economizar Água',
                'categoria': categorias[4],
                'resumo': 'Descubra 7 maneiras criativas e práticas de economizar água em casa sem perder o conforto.',
                'conteudo': '''
A água é um recurso precioso e cada gota conta. Aqui estão 7 formas criativas de economizar água em casa sem perder o conforto.

## 1. Capture água da chuva

Coloque baldes e garrafas para captar água da chuva. Use para regar plantas ou lavar áreas externas.

## 2. Reutilize água da máquina de lavar

A água do último enxágue ainda está limpa e pode ser usada para lavar quintais ou regar jardins.

## 3. Tome banhos mais eficientes

Desligue o chuveiro para se ensaboar e use um balde para captar a água fria inicial - ela pode regar plantas depois.

## 4. Instale dispositivos economizadores

Redutores de vazão nas torneiras e chuveiros podem diminuir o consumo em até 50% sem afetar o conforto.

## 5. Conserte vazamentos imediatamente

Uma torneira pingando desperdiça até 46 litros por dia. Um vaso sanitário com vazamento pode desperdiçar 30 litros por hora!

## 6. Use a máquina de lavar apenas cheia

Junte roupas e use a máquina sempre com carga completa. Isso economiza água e energia.

## 7. Crie um jardim de plantas nativas

Plantas nativas precisam de menos água e são mais resistentes ao clima local.

Pequenas mudanças de hábito podem resultar em grandes economias!
                '''
            }
        ]

        posts = []
        for i, post_data in enumerate(posts_data):
            slug = slugify(post_data['titulo'])
            
            post, created = Post.objects.get_or_create(
                titulo=post_data['titulo'],
                defaults={
                    'slug': slug,
                    'categoria': post_data['categoria'],
                    'resumo': post_data['resumo'],
                    'conteudo': post_data['conteudo'],
                    'data_publicacao': datetime.now() - timedelta(days=i*3),
                    'status': 'publicado',
                    'autor_id': 1,  # Assumindo que existe um superuser com id 1
                    'destaque': i < 2  # Primeiros 2 posts em destaque
                }
            )
            posts.append(post)
            if created:
                self.stdout.write(f'Post criado: {post.titulo}')

        # Criar dicas sustentáveis
        dicas_data = [
            {
                'titulo': 'Desligue a luz ao sair do ambiente',
                'descricao': 'Um hábito simples que pode economizar até 10% da sua conta de luz.',
                'categoria': categorias[0],
                'dificuldade': 'facil',
                'tempo_estimado': '1 segundo',
                'impacto_ambiental': 'Reduz o consumo de energia elétrica e consequentemente as emissões de CO2.'
            },
            {
                'titulo': 'Use sacolas reutilizáveis',
                'descricao': 'Substitua sacolas plásticas por ecobags. Uma sacola plástica demora até 100 anos para se decompor.',
                'categoria': categorias[5],
                'dificuldade': 'facil',
                'tempo_estimado': '1 minuto',
                'impacto_ambiental': 'Reduz drasticamente o uso de plástico descartável e a poluição do meio ambiente.'
            },
            {
                'titulo': 'Prefira alimentos orgânicos e locais',
                'descricao': 'Alimentos produzidos perto de você geram menos CO2 no transporte e apoiam produtores locais.',
                'categoria': categorias[1],
                'dificuldade': 'medio',
                'tempo_estimado': '30 minutos de pesquisa',
                'impacto_ambiental': 'Reduz emissões de transporte e apoia agricultura sustentável.'
            },
            {
                'titulo': 'Use transporte coletivo',
                'descricao': 'Um ônibus substitui aproximadamente 40 carros, reduzindo significativamente a poluição.',
                'categoria': categorias[2],
                'dificuldade': 'facil',
                'tempo_estimado': 'Diário',
                'impacto_ambiental': 'Reduz drasticamente as emissões de CO2 por pessoa transportada.'
            },
            {
                'titulo': 'Separar lixo reciclável',
                'descricao': 'A reciclagem de 1 tonelada de papel salva 17 árvores e economiza 50% da água necessária.',
                'categoria': categorias[3],
                'dificuldade': 'facil',
                'tempo_estimado': '5 minutos por dia',
                'impacto_ambiental': 'Reduz o lixo em aterros e permite a reutilização de materiais.'
            },
            {
                'titulo': 'Feche a torneira ao escovar os dentes',
                'descricao': 'Essa simples ação pode economizar até 12 litros de água por escovação.',
                'categoria': categorias[4],
                'dificuldade': 'facil',
                'tempo_estimado': '1 segundo',
                'impacto_ambiental': 'Preserva recursos hídricos preciosos.'
            },
            {
                'titulo': 'Plante uma árvore',
                'descricao': 'Uma árvore absorve aproximadamente 22kg de CO2 por ano e produz oxigênio para 2 pessoas.',
                'categoria': categorias[5],
                'dificuldade': 'medio',
                'tempo_estimado': '2 horas',
                'impacto_ambiental': 'Absorve CO2, produz oxigênio e melhora a qualidade do ar.'
            },
            {
                'titulo': 'Use lâmpadas LED',
                'descricao': 'Lâmpadas LED consomem 80% menos energia e duram 25 vezes mais que lâmpadas incandescentes.',
                'categoria': categorias[0],
                'dificuldade': 'facil',
                'tempo_estimado': '10 minutos por lâmpada',
                'impacto_ambiental': 'Reduz significativamente o consumo de energia elétrica.'
            }
        ]

        for dica_data in dicas_data:
            dica, created = DicaSustentavel.objects.get_or_create(
                titulo=dica_data['titulo'],
                defaults=dica_data
            )
            if created:
                self.stdout.write(f'Dica criada: {dica.titulo}')

        # Criar alguns comentários de exemplo
        comentarios_data = [
            {
                'post': posts[0],
                'nome': 'Maria Silva',
                'email': 'maria@email.com',
                'conteudo': 'Excelente artigo! Já implementei 3 dessas dicas e realmente funciona.'
            },
            {
                'post': posts[1],
                'nome': 'João Santos',
                'email': 'joao@email.com',
                'conteudo': 'Muito útil! Vou começar minha horta este fim de semana.'
            },
            {
                'post': posts[2],
                'nome': 'Ana Costa',
                'email': 'ana@email.com',
                'conteudo': 'Uso bicicleta há 2 anos e confirmo: é libertador!'
            }
        ]

        for com_data in comentarios_data:
            comentario, created = Comentario.objects.get_or_create(
                post=com_data['post'],
                nome=com_data['nome'],
                defaults=com_data
            )
            if created:
                self.stdout.write(f'Comentário criado: {comentario.nome} em {comentario.post.titulo}')

        self.stdout.write(
            self.style.SUCCESS('Dados do blog populados com sucesso!')
        )
