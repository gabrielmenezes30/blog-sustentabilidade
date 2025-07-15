from django.core.management.base import BaseCommand
from apps.models import DicaReducaoCarbono


class Command(BaseCommand):
    help = 'Populate database with sample carbon reduction tips'

    def handle(self, *args, **options):
        dicas = [
            {
                'titulo': 'Use transporte público ou bicicleta',
                'descricao': 'Substitua o carro por transporte público, bicicleta ou caminhada sempre que possível. Uma viagem de ônibus emite 80% menos CO₂ que a mesma viagem de carro.',
                'categoria': 'transporte',
                'reducao_estimada_kg_ano': 2400,
                'prioridade': 'alta',
                'dificuldade': 'media'
            },
            {
                'titulo': 'Pratique carona solidária',
                'descricao': 'Compartilhe viagens com colegas, amigos ou use aplicativos de carona. Dividir o carro pode reduzir significativamente as emissões por pessoa.',
                'categoria': 'transporte',
                'reducao_estimada_kg_ano': 1200,
                'prioridade': 'alta',
                'dificuldade': 'baixa'
            },
            {
                'titulo': 'Considere um carro híbrido ou elétrico',
                'descricao': 'Se for comprar um carro, considere modelos híbridos ou elétricos. Eles podem reduzir as emissões em até 50% comparado aos carros convencionais.',
                'categoria': 'transporte',
                'reducao_estimada_kg_ano': 3000,
                'prioridade': 'alta',
                'dificuldade': 'alta'
            },
            {
                'titulo': 'Evite voos desnecessários',
                'descricao': 'Um voo nacional pode gerar até 300kg de CO₂ por pessoa. Prefira videoconferências para reuniões e destinos nacionais para férias.',
                'categoria': 'transporte',
                'reducao_estimada_kg_ano': 1500,
                'prioridade': 'media',
                'dificuldade': 'media'
            },
            {
                'titulo': 'Troque lâmpadas por LED',
                'descricao': 'Lâmpadas LED consomem até 80% menos energia que as incandescentes e duram 25 vezes mais. Uma troca simples com grande impacto.',
                'categoria': 'energia',
                'reducao_estimada_kg_ano': 200,
                'prioridade': 'media',
                'dificuldade': 'baixa'
            },
            {
                'titulo': 'Desligue aparelhos da tomada',
                'descricao': 'Aparelhos em stand-by consomem energia mesmo desligados. Tire da tomada TVs, computadores e eletrodomésticos quando não estiver usando.',
                'categoria': 'energia',
                'reducao_estimada_kg_ano': 300,
                'prioridade': 'media',
                'dificuldade': 'baixa'
            },
            {
                'titulo': 'Use ar condicionado com moderação',
                'descricao': 'Configure o ar condicionado em 24°C e use ventiladores para circular o ar. Cada grau a menos no AC aumenta o consumo em 8%.',
                'categoria': 'energia',
                'reducao_estimada_kg_ano': 400,
                'prioridade': 'media',
                'dificuldade': 'baixa'
            },
            {
                'titulo': 'Instale painéis solares',
                'descricao': 'Energia solar pode suprir até 90% do consumo residencial. O investimento se paga em 4-6 anos e reduz drasticamente sua pegada.',
                'categoria': 'energia',
                'reducao_estimada_kg_ano': 2000,
                'prioridade': 'alta',
                'dificuldade': 'alta'
            },
            {
                'titulo': 'Isole melhor sua casa',
                'descricao': 'Bom isolamento térmico reduz a necessidade de aquecimento e refrigeração. Vede janelas e portas e considere isolamento no teto.',
                'categoria': 'energia',
                'reducao_estimada_kg_ano': 800,
                'prioridade': 'media',
                'dificuldade': 'media'
            },
            {
                'titulo': 'Reduza o consumo de carne vermelha',
                'descricao': 'A produção de carne bovina gera 20x mais CO₂ que proteínas vegetais. Reduza para 2-3 vezes por semana e experimente proteínas alternativas.',
                'categoria': 'alimentacao',
                'reducao_estimada_kg_ano': 700,
                'prioridade': 'alta',
                'dificuldade': 'media'
            },
            {
                'titulo': 'Prefira alimentos locais e sazonais',
                'descricao': 'Alimentos transportados por longas distâncias geram mais CO₂. Compre em feiras locais e consuma frutas e verduras da época.',
                'categoria': 'alimentacao',
                'reducao_estimada_kg_ano': 300,
                'prioridade': 'media',
                'dificuldade': 'baixa'
            },
            {
                'titulo': 'Evite desperdício de alimentos',
                'descricao': 'Planeje refeições, armazene corretamente e reaproveite sobras. 30% dos alimentos produzidos são desperdiçados globalmente.',
                'categoria': 'alimentacao',
                'reducao_estimada_kg_ano': 400,
                'prioridade': 'media',
                'dificuldade': 'baixa'
            },
            {
                'titulo': 'Cultive uma horta caseira',
                'descricao': 'Cultivar próprios alimentos elimina transporte e embalagens. Comece com temperos e ervas em vasos na janela.',
                'categoria': 'alimentacao',
                'reducao_estimada_kg_ano': 150,
                'prioridade': 'baixa',
                'dificuldade': 'media'
            },
            {
                'titulo': 'Beba mais água da torneira',
                'descricao': 'Água engarrafada gera 1000x mais CO₂ que a da torneira. Use filtros e garrafas reutilizáveis.',
                'categoria': 'alimentacao',
                'reducao_estimada_kg_ano': 100,
                'prioridade': 'baixa',
                'dificuldade': 'baixa'
            },
            {
                'titulo': 'Compre roupas usadas ou duráveis',
                'descricao': 'A indústria têxtil é uma das mais poluentes. Prefira brechós, roupas de qualidade que durem mais ou marcas sustentáveis.',
                'categoria': 'consumo',
                'reducao_estimada_kg_ano': 300,
                'prioridade': 'media',
                'dificuldade': 'baixa'
            },
            {
                'titulo': 'Repare ao invés de descartar',
                'descricao': 'Conserte eletrodomésticos, sapatos e roupas ao invés de comprar novos. Muitas vezes o reparo custa menos que a substituição.',
                'categoria': 'consumo',
                'reducao_estimada_kg_ano': 200,
                'prioridade': 'media',
                'dificuldade': 'baixa'
            },
            {
                'titulo': 'Use produtos digitais',
                'descricao': 'Prefira recibos digitais, leitura online e streaming ao invés de produtos físicos. Cancele assinaturas de revistas desnecessárias.',
                'categoria': 'consumo',
                'reducao_estimada_kg_ano': 50,
                'prioridade': 'baixa',
                'dificuldade': 'baixa'
            },
            {
                'titulo': 'Recicle corretamente',
                'descricao': 'Separe lixo reciclável e orgânico. Reciclar 1 tonelada de papel salva 17 árvores e reduz emissões em 1 tonelada de CO₂.',
                'categoria': 'consumo',
                'reducao_estimada_kg_ano': 250,
                'prioridade': 'media',
                'dificuldade': 'baixa'
            },
            {
                'titulo': 'Composte resíduos orgânicos',
                'descricao': 'Faça compostagem dos restos de comida. Além de reduzir lixo, você produz adubo natural para plantas.',
                'categoria': 'consumo',
                'reducao_estimada_kg_ano': 180,
                'prioridade': 'media',
                'dificuldade': 'media'
            },
            {
                'titulo': 'Trabalhe em casa quando possível',
                'descricao': 'Home office elimina deslocamentos e reduz consumo de energia em escritórios. Negocie alguns dias remotos com seu empregador.',
                'categoria': 'transporte',
                'reducao_estimada_kg_ano': 1000,
                'prioridade': 'alta',
                'dificuldade': 'baixa'
            }
        ]

        for dica_data in dicas:
            dica, created = DicaReducaoCarbono.objects.get_or_create(
                titulo=dica_data['titulo'],
                defaults=dica_data
            )
            if created:
                self.stdout.write(
                    self.style.SUCCESS(f'Dica criada: {dica.titulo}')
                )
            else:
                self.stdout.write(
                    self.style.WARNING(f'Dica já existe: {dica.titulo}')
                )

        self.stdout.write(
            self.style.SUCCESS(f'Processo concluído! Total de dicas: {DicaReducaoCarbono.objects.count()}')
        )
