from django.utils import timezone
from datetime import datetime, timedelta
from .models import CustomUser, Emblema, UsuarioEmblema, MetricasUsuario
from apps.models import CalculoPegadaCarbono


class EmblemaService:
    """Serviço para gerenciamento de emblemas"""
    
    @staticmethod
    def criar_emblemas_iniciais():
        """Cria os emblemas padrão do sistema"""
        
        emblemas = [
            # Emblemas de Boas-vindas e Primeiros Passos
            {
                'nome': 'Primeiro Passo Verde',
                'descricao': 'Fez seu primeiro cálculo de pegada de carbono',
                'icone': 'fas fa-seedling',
                'cor': '#4CAF50',
                'tipo': 'especial',
                'raridade': 'bronze',
                'criterio_tipo': 'primeiro_calculo',
                'criterio_valor': 1,
                'pontos_experiencia': 100,
            },
            {
                'nome': 'Bem-vindo à Comunidade',
                'descricao': 'Criou sua conta no EcoVida',
                'icone': 'fas fa-heart',
                'cor': '#FF9800',
                'tipo': 'especial',
                'raridade': 'bronze',
                'criterio_tipo': 'cadastro',
                'criterio_valor': 1,
                'pontos_experiencia': 50,
            },
            
            # Emblemas de Frequência de Uso
            {
                'nome': 'Calculador Regular',
                'descricao': 'Realizou 5 cálculos de pegada de carbono',
                'icone': 'fas fa-calculator',
                'cor': '#2196F3',
                'tipo': 'frequencia',
                'raridade': 'bronze',
                'criterio_tipo': 'total_calculos',
                'criterio_valor': 5,
                'pontos_experiencia': 150,
            },
            {
                'nome': 'Eco-Monitorador',
                'descricao': 'Realizou 15 cálculos de pegada de carbono',
                'icone': 'fas fa-chart-line',
                'cor': '#2196F3',
                'tipo': 'frequencia',
                'raridade': 'prata',
                'criterio_tipo': 'total_calculos',
                'criterio_valor': 15,
                'pontos_experiencia': 300,
            },
            {
                'nome': 'Mestre das Métricas',
                'descricao': 'Realizou 50 cálculos de pegada de carbono',
                'icone': 'fas fa-trophy',
                'cor': '#FF9800',
                'tipo': 'frequencia',
                'raridade': 'ouro',
                'criterio_tipo': 'total_calculos',
                'criterio_valor': 50,
                'pontos_experiencia': 500,
            },
            
            # Emblemas de Redução de Pegada
            {
                'nome': 'Primeira Redução',
                'descricao': 'Conseguiu reduzir sua pegada de carbono pela primeira vez',
                'icone': 'fas fa-arrow-down',
                'cor': '#4CAF50',
                'tipo': 'reducao',
                'raridade': 'bronze',
                'criterio_tipo': 'primeira_reducao',
                'criterio_valor': 1,
                'pontos_experiencia': 200,
            },
            {
                'nome': 'Redutor Eficiente',
                'descricao': 'Reduziu sua pegada em mais de 1 tonelada de CO2/ano',
                'icone': 'fas fa-leaf',
                'cor': '#4CAF50',
                'tipo': 'reducao',
                'raridade': 'prata',
                'criterio_tipo': 'reducao_total',
                'criterio_valor': 1.0,
                'pontos_experiencia': 400,
            },
            {
                'nome': 'Campeão do Clima',
                'descricao': 'Reduziu sua pegada em mais de 3 toneladas de CO2/ano',
                'icone': 'fas fa-medal',
                'cor': '#FFD700',
                'tipo': 'reducao',
                'raridade': 'ouro',
                'criterio_tipo': 'reducao_total',
                'criterio_valor': 3.0,
                'pontos_experiencia': 800,
            },
            {
                'nome': 'Herói Ambiental',
                'descricao': 'Reduziu sua pegada em mais de 5 toneladas de CO2/ano',
                'icone': 'fas fa-crown',
                'cor': '#9C27B0',
                'tipo': 'reducao',
                'raridade': 'platina',
                'criterio_tipo': 'reducao_total',
                'criterio_valor': 5.0,
                'pontos_experiencia': 1200,
            },
            
            # Emblemas de Melhoria Contínua
            {
                'nome': 'Persistente Verde',
                'descricao': 'Melhorou sua pegada por 3 meses consecutivos',
                'icone': 'fas fa-chart-area',
                'cor': '#4CAF50',
                'tipo': 'melhoria',
                'raridade': 'prata',
                'criterio_tipo': 'melhorias_consecutivas',
                'criterio_valor': 3,
                'pontos_experiencia': 350,
            },
            {
                'nome': 'Dedicado Sustentável',
                'descricao': 'Melhorou sua pegada por 6 meses consecutivos',
                'icone': 'fas fa-fire',
                'cor': '#FF5722',
                'tipo': 'melhoria',
                'raridade': 'ouro',
                'criterio_tipo': 'melhorias_consecutivas',
                'criterio_valor': 6,
                'pontos_experiencia': 600,
            },
            
            # Emblemas Especiais e Metas
            {
                'nome': 'Meta Atingida',
                'descricao': 'Atingiu sua meta anual de redução de CO2',
                'icone': 'fas fa-bullseye',
                'cor': '#FF9800',
                'tipo': 'especial',
                'raridade': 'ouro',
                'criterio_tipo': 'meta_anual',
                'criterio_valor': 100,  # 100% da meta
                'pontos_experiencia': 1000,
            },
            {
                'nome': 'Abaixo da Média Mundial',
                'descricao': 'Sua pegada está abaixo da média mundial (4.5 ton/ano)',
                'icone': 'fas fa-globe',
                'cor': '#2196F3',
                'tipo': 'especial',
                'raridade': 'prata',
                'criterio_tipo': 'abaixo_media_mundial',
                'criterio_valor': 4.5,
                'pontos_experiencia': 400,
            },
            {
                'nome': 'Cidadão Sustentável',
                'descricao': 'Pegada abaixo de 2 toneladas/ano (meta brasileira)',
                'icone': 'fas fa-flag',
                'cor': '#4CAF50',
                'tipo': 'especial',
                'raridade': 'ouro',
                'criterio_tipo': 'meta_brasileira',
                'criterio_valor': 2.0,
                'pontos_experiencia': 600,
            },
            {
                'nome': 'Guardião do Acordo de Paris',
                'descricao': 'Pegada abaixo de 1.5 toneladas/ano (meta global)',
                'icone': 'fas fa-star',
                'cor': '#9C27B0',
                'tipo': 'especial',
                'raridade': 'diamante',
                'criterio_tipo': 'acordo_paris',
                'criterio_valor': 1.5,
                'pontos_experiencia': 1500,
            },
            
            # Emblemas Sazonais
            {
                'nome': 'Defensor da Terra',
                'descricao': 'Fez um cálculo no Dia da Terra (22 de abril)',
                'icone': 'fas fa-earth-americas',
                'cor': '#4CAF50',
                'tipo': 'sazonais',
                'raridade': 'prata',
                'criterio_tipo': 'dia_terra',
                'criterio_valor': 1,
                'pontos_experiencia': 300,
            },
            {
                'nome': 'Eco-Natal',
                'descricao': 'Calculou sua pegada em dezembro (Natal sustentável)',
                'icone': 'fas fa-tree',
                'cor': '#4CAF50',
                'tipo': 'sazonais',
                'raridade': 'bronze',
                'criterio_tipo': 'natal_verde',
                'criterio_valor': 1,
                'pontos_experiencia': 200,
            },
        ]
        
        for emblema_data in emblemas:
            Emblema.objects.get_or_create(
                nome=emblema_data['nome'],
                defaults=emblema_data
            )
    
    @staticmethod
    def verificar_emblema_específico(usuario, tipo_criterio, valor):
        """Verifica se o usuário merece um emblema específico"""
        emblemas = Emblema.objects.filter(
            criterio_tipo=tipo_criterio,
            criterio_valor__lte=valor,
            ativo=True
        )
        
        emblemas_conquistados = []
        for emblema in emblemas:
            usuario_emblema, created = UsuarioEmblema.objects.get_or_create(
                usuario=usuario,
                emblema=emblema
            )
            
            if created:
                # Adiciona experiência
                usuario.adicionar_experiencia(emblema.pontos_experiencia)
                emblemas_conquistados.append(emblema)
        
        return emblemas_conquistados


class GamificacaoService:
    """Serviço principal para gamificação"""
    
    @staticmethod
    def verificar_emblemas_usuario(usuario):
        """Verifica todos os emblemas que o usuário pode ter conquistado"""
        emblemas_novos = []
        
        # Verificar se o usuário tem métricas (sem tentar criar)
        try:
            metricas = usuario.metricas
        except MetricasUsuario.DoesNotExist:
            # Se não tem métricas ainda, não pode verificar emblemas
            return []
        
        # 1. Emblema de cadastro
        if not UsuarioEmblema.objects.filter(usuario=usuario, emblema__criterio_tipo='cadastro').exists():
            emblemas_cadastro = EmblemaService.verificar_emblema_específico(usuario, 'cadastro', 1)
            emblemas_novos.extend(emblemas_cadastro)
        
        # 2. Emblemas de quantidade de cálculos
        total_calculos = metricas.total_calculos
        if total_calculos > 0:
            emblemas_calculos = EmblemaService.verificar_emblema_específico(usuario, 'total_calculos', total_calculos)
            emblemas_novos.extend(emblemas_calculos)
            
            # Primeiro cálculo
            if total_calculos == 1:
                emblemas_primeiro = EmblemaService.verificar_emblema_específico(usuario, 'primeiro_calculo', 1)
                emblemas_novos.extend(emblemas_primeiro)
        
        # 3. Emblemas de redução
        if metricas.reducao_total_alcancada > 0:
            emblemas_reducao = EmblemaService.verificar_emblema_específico(usuario, 'reducao_total', metricas.reducao_total_alcancada)
            emblemas_novos.extend(emblemas_reducao)
            
            # Primeira redução
            if not UsuarioEmblema.objects.filter(usuario=usuario, emblema__criterio_tipo='primeira_reducao').exists():
                emblemas_primeira_reducao = EmblemaService.verificar_emblema_específico(usuario, 'primeira_reducao', 1)
                emblemas_novos.extend(emblemas_primeira_reducao)
        
        # 4. Emblemas de melhorias consecutivas
        if metricas.sequencia_melhorias > 0:
            emblemas_melhorias = EmblemaService.verificar_emblema_específico(usuario, 'melhorias_consecutivas', metricas.sequencia_melhorias)
            emblemas_novos.extend(emblemas_melhorias)
        
        # 5. Emblemas baseados na pegada atual
        ultimo_calculo = usuario.calculos_carbono.last() if hasattr(usuario, 'calculos_carbono') else None
        if ultimo_calculo:
            pegada_atual = ultimo_calculo.co2_total_ano
            
            # Abaixo da média mundial
            if pegada_atual < 4.5:
                emblemas_media = EmblemaService.verificar_emblema_específico(usuario, 'abaixo_media_mundial', 4.5)
                emblemas_novos.extend(emblemas_media)
            
            # Meta brasileira
            if pegada_atual < 2.0:
                emblemas_brasil = EmblemaService.verificar_emblema_específico(usuario, 'meta_brasileira', 2.0)
                emblemas_novos.extend(emblemas_brasil)
            
            # Acordo de Paris
            if pegada_atual < 1.5:
                emblemas_paris = EmblemaService.verificar_emblema_específico(usuario, 'acordo_paris', 1.5)
                emblemas_novos.extend(emblemas_paris)
        
        # 6. Emblemas de meta anual
        progresso_meta = metricas.calcular_progresso_meta()
        if progresso_meta and progresso_meta >= 100:
            emblemas_meta = EmblemaService.verificar_emblema_específico(usuario, 'meta_anual', 100)
            emblemas_novos.extend(emblemas_meta)
        
        # 7. Emblemas sazonais
        hoje = timezone.now().date()
        
        # Dia da Terra (22 de abril)
        if hoje.month == 4 and hoje.day == 22:
            if total_calculos > 0:  # Fez cálculo hoje
                ultimo_calculo_data = metricas.ultima_calculadora.date() if metricas.ultima_calculadora else None
                if ultimo_calculo_data == hoje:
                    emblemas_terra = EmblemaService.verificar_emblema_específico(usuario, 'dia_terra', 1)
                    emblemas_novos.extend(emblemas_terra)
        
        # Natal Verde (dezembro)
        if hoje.month == 12:
            if total_calculos > 0:
                ultimo_calculo_data = metricas.ultima_calculadora.date() if metricas.ultima_calculadora else None
                if ultimo_calculo_data and ultimo_calculo_data.month == 12:
                    emblemas_natal = EmblemaService.verificar_emblema_específico(usuario, 'natal_verde', 1)
                    emblemas_novos.extend(emblemas_natal)
        
        return emblemas_novos
    
    @staticmethod
    def processar_novo_calculo(usuario, calculo):
        """Processa um novo cálculo e atualiza gamificação"""
        # Atualizar métricas
        metricas, created = MetricasUsuario.objects.get_or_create(usuario=usuario)
        
        # Verificar se houve redução
        calculos_anteriores = usuario.calculos_carbono.exclude(id=calculo.id).order_by('-data_calculo') if hasattr(usuario, 'calculos_carbono') else None
        if calculos_anteriores and calculos_anteriores.exists():
            calculo_anterior = calculos_anteriores.first()
            if calculo.co2_total_ano < calculo_anterior.co2_total_ano:
                reducao = calculo_anterior.co2_total_ano - calculo.co2_total_ano
                metricas.reducao_total_alcancada += reducao
                metricas.sequencia_melhorias += 1
            else:
                metricas.sequencia_melhorias = 0  # Reset da sequência
        
        # Atualizar métricas
        metricas.atualizar_metricas(calculo)
        
        # Adicionar experiência por fazer cálculo
        experiencia_calculo = 50  # Experiência base por cálculo
        usuario.adicionar_experiencia(experiencia_calculo)
        
        # Verificar novos emblemas
        emblemas_novos = GamificacaoService.verificar_emblemas_usuario(usuario)
        
        return {
            'emblemas_novos': emblemas_novos,
            'experiencia_ganha': experiencia_calculo,
            'nivel_anterior': usuario.nivel,  # Pode ter mudado em verificar_emblemas_usuario
        }
    
    @staticmethod
    def obter_dicas_gamificacao(usuario):
        """Retorna dicas personalizadas para o usuário melhorar sua gamificação"""
        dicas = []
        metricas = usuario.metricas if hasattr(usuario, 'metricas') else None
        
        if not metricas:
            return ["Faça seu primeiro cálculo de pegada de carbono para começar sua jornada!"]
        
        # Dicas baseadas em cálculos
        if metricas.total_calculos < 5:
            dicas.append(f"Faça mais {5 - metricas.total_calculos} cálculos para conquistar o emblema 'Calculador Regular'!")
        
        # Dicas baseadas em redução
        if metricas.reducao_total_alcancada < 1.0:
            dicas.append("Tente reduzir sua pegada de carbono em 1 tonelada para conquistar o emblema 'Redutor Eficiente'!")
        
        # Dicas de meta
        if not usuario.meta_reducao_anual:
            dicas.append("Defina uma meta anual de redução no seu perfil para acompanhar seu progresso!")
        
        # Dicas de perfil público
        if not usuario.publico:
            dicas.append("Torne seu perfil público para aparecer no ranking de usuários mais sustentáveis!")
        
        # Dicas de nível
        if usuario.nivel < 3:
            exp_necessaria = usuario.experiencia_para_proximo_nivel()
            dicas.append(f"Você precisa de mais {exp_necessaria} pontos de experiência para subir para o nível {usuario.nivel + 1}!")
        
        return dicas[:3]  # Máximo 3 dicas por vez
