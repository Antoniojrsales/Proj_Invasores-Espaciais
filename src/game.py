#--Bibliotecas--#
import pygame
import sys
import os
import random
from src.settings import TITULO_JOGO, LARGURA_TELA, ALTURA_TELA, COR_PRETO, ESTADO_JOGANDO, VELOCIDADE_INIMIGO, VIDAS_JOGADOR, ESTADO_GAME_OVER, PONTOS_INIMIGO, DESCIDA_INIMIGOS, COR_BRANCO, FPS, COR_TITULO, COR_INSTRUCAO, NOME_FONTE, COR_SOMBRA, OFFSET_SOMBRA, ESTADO_MENU, PONTOS_METEORO, PONTOS_SATELITE
from src.player import Player
from src.laser import Laser
from src.enemy import Enemy
from src.menu import Menu
from src.meteor import Meteor
from src.enemy_laser import EnemyLaser
from src.satelite import Satelite

class Game:
    def __init__(self):
        #--Inicializa o Pygame, a tela, o relógio, carrega os dados e define os estados iniciais.--#
        pygame.init()
        pygame.font.init()
        pygame.mixer.init()
        
        self.tela = pygame.display.set_mode((LARGURA_TELA, ALTURA_TELA))
        pygame.display.set_caption(TITULO_JOGO)
        self.relogio = pygame.time.Clock()
        self.rodando_app = True
        self.carregar_dados()
        
        self.estado_atual = ESTADO_MENU
        self.estado_anterior = None

    def carregar_dados(self):
        #--Carrega todos os assets (imagens, sons) do jogo para otimizar o desempenho.--#
        pasta_img = os.path.join(os.path.dirname(__file__), '..', 'assets', 'img')
        pasta_som = os.path.join(os.path.dirname(__file__), '..', 'assets', 'sound')
        
        # Carrega os backgrounds
        try:
            menu_bg_original = pygame.image.load(os.path.join(pasta_img, 'MenuBg.png')).convert()
            self.menu_background_img = pygame.transform.scale(menu_bg_original, (LARGURA_TELA, ALTURA_TELA))
        except pygame.error:
            self.menu_background_img = pygame.Surface((LARGURA_TELA, ALTURA_TELA)); self.menu_background_img.fill(COR_PRETO)
        try:
            game_bg_original = pygame.image.load(os.path.join(pasta_img, 'space_03.png')).convert()
            self.game_background_img = pygame.transform.scale(game_bg_original, (LARGURA_TELA, ALTURA_TELA))
        except pygame.error:
            self.game_background_img = pygame.Surface((LARGURA_TELA, ALTURA_TELA)); self.game_background_img.fill(COR_PRETO)
        
        # Carrega o ícone de vida
        try:
            player_img_original = pygame.image.load(os.path.join(pasta_img, 'spaceShips_002.png')).convert_alpha()
            self.player_vida_icon = pygame.transform.scale(player_img_original, (25, 19))
        except pygame.error:
            self.player_vida_icon = pygame.Surface((25, 19)); self.player_vida_icon.fill(COR_BRANCO)

        # Carrega as músicas (não as toca ainda)
        try:
            self.musica_menu = os.path.join(pasta_som, 'Menu.mp3')
            self.musica_jogo = os.path.join(pasta_som, 'Level1.mp3')
            self.musica_game_over = os.path.join(pasta_som, 'Score.mp3')
        except FileNotFoundError:
            print("Aviso: Músicas não encontradas. O jogo rodará sem áudio.")
            self.musica_menu, self.musica_jogo, self.musica_game_over = None, None, None
                
    def gerenciar_musica(self):
        #--Controla a trilha sonora do jogo, trocando a música de acordo com a mudança de estado (Menu, Jogo, Game Over).--#
        if self.estado_atual == ESTADO_MENU and self.musica_menu:
            pygame.mixer.music.load(self.musica_menu)
            pygame.mixer.music.play(loops=-1)
        elif self.estado_atual == ESTADO_JOGANDO and self.musica_jogo:
            pygame.mixer.music.load(self.musica_jogo)
            pygame.mixer.music.play(loops=-1)
        elif self.estado_atual == ESTADO_GAME_OVER and self.musica_game_over:
            pygame.mixer.music.load(self.musica_game_over)
            pygame.mixer.music.play(loops=0)

    def setup_novo_jogo(self):
        #--Prepara os sprites e variáveis para uma nova partida.--#
        self.all_sprites = pygame.sprite.Group()
        self.lasers = pygame.sprite.Group()
        self.enemies = pygame.sprite.Group()
        self.enemy_lasers = pygame.sprite.Group()
        self.meteors = pygame.sprite.Group()
        self.satelite = pygame.sprite.Group()

        self.player = Player()
        self.all_sprites.add(self.player)
        
        self.velocidade_inimigos_x = VELOCIDADE_INIMIGO
        self.score = 0
        self.vidas_jogador = VIDAS_JOGADOR
        
        self.ultimo_tiro_inimigo = pygame.time.get_ticks()
        self.intervalo_tiro_inimigo = random.randint(1000, 3000)

        self.ultimo_meteoro = pygame.time.get_ticks()
        self.intervalo_meteoro = random.randint(2000, 5000)

        self.ultimo_satelite = pygame.time.get_ticks()
        self.intervalo_satelite = random.randint(2000, 5000)

        self.gerar_inimigos()

        caminho_musica = os.path.join(os.path.dirname(__file__), '..', 'assets', 'sound', 'Level1.mp3')
        pygame.mixer.music.load(caminho_musica)
        pygame.mixer.music.play(loops=-1)
        self.musica_game_over_tocada = False

    def gerar_inimigos(self):
       #--Gera uma grade de inimigos no topo da tela.--#
        for linha in range(4):
            for coluna in range(8):
                x = 50 + coluna * 80
                y = 50 + linha * 60
                inimigo = Enemy(x, y)
                self.all_sprites.add(inimigo)
                self.enemies.add(inimigo)

    def run(self):
        #--Executa o loop principal do aplicativo, gerenciando a máquina de estados (Menu, Jogo, Game Over) e a troca de música.--#
        while self.rodando_app:
            self.relogio.tick(FPS)
            if self.estado_atual != self.estado_anterior:
                self.gerenciar_musica()
                self.estado_anterior = self.estado_atual

            if self.estado_atual == ESTADO_MENU:
                self.run_menu()
            elif self.estado_atual == ESTADO_JOGANDO:
                self.run_jogo()
            elif self.estado_atual == ESTADO_GAME_OVER:
                self.run_game_over()
        
        pygame.quit()
        sys.exit()

    def run_menu(self):
        #--Executa a lógica de um único frame da tela de menu--#
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT: self.rodando_app = False
            if evento.type == pygame.KEYDOWN and evento.key == pygame.K_RETURN:
                self.setup_novo_jogo()
                self.estado_atual = ESTADO_JOGANDO
        
        self.tela.blit(self.menu_background_img, (0, 0))
        self.draw_text(TITULO_JOGO, 64, COR_TITULO, LARGURA_TELA / 2, ALTURA_TELA / 4)
        self.draw_text("Pressione ENTER para começar", 22, COR_INSTRUCAO, LARGURA_TELA / 2, ALTURA_TELA / 2)
        pygame.display.flip()

    def run_jogo(self):
        #--Orquestra um único frame da partida, chamando os métodos de eventos, atualização da lógica e desenho.--#
        self.eventos_jogo()
        self.update_jogo()
        self.draw_jogo()

    def run_game_over(self):
        #--Executa a lógica de um único frame da tela de Game Over--#
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT: self.rodando_app = False
            if evento.type == pygame.KEYDOWN and evento.key == pygame.K_RETURN:
                self.estado_atual = ESTADO_MENU
        self.draw_game_over()

    def eventos_jogo(self):
        #--Processa as entradas do usuário (teclado, fechar janela) durante a partida.--#
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                self.rodando_app = False
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_SPACE:
                    laser = self.player.shoot()
                    self.all_sprites.add(laser); self.lasers.add(laser)

    def eventos_game_over(self):
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                self.rodando_app = False
                self.estado_atual = 'SAIR_DA_PARTIDA'
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_RETURN:
                    self.estado_atual = 'SAIR_DA_PARTIDA' # Sai para o lo

    def update_jogo(self):
        #--Atualiza o estado de todos os sprites e verifica todas as colisões a cada frame.--#
        self.all_sprites.update()
        self.update_inimigos()
        self.checar_tiro_inimigo()
        self.checar_geracao_meteoro()
        self.checar_geracao_satelite()

        #--Laser do jogador vs. Inimigo--#
        colisoes_inimigos = pygame.sprite.groupcollide(self.lasers, self.enemies, True, True)
        if colisoes_inimigos:
            self.score += len(colisoes_inimigos) * PONTOS_INIMIGO

        #--Laser do jogador vs. Meteoro--#
        colisoes_meteoros = pygame.sprite.groupcollide(self.lasers, self.meteors, True, True)
        if colisoes_meteoros:
            self.score += len(colisoes_meteoros) * PONTOS_METEORO

        #--Laser do jogador vs. Satélite--#
        colisoes_satelites = pygame.sprite.groupcollide(self.lasers, self.satelite, True, True)
        if colisoes_satelites:
            self.score += len(colisoes_satelites) * PONTOS_SATELITE

        #--Laser inimigo vs. Jogador--#
        colisoes_jogador_laser = pygame.sprite.spritecollide(self.player, self.enemy_lasers, True)
        if colisoes_jogador_laser:
            self.vidas_jogador -= 1
            if self.vidas_jogador <= 0:
                self.estado_atual = ESTADO_GAME_OVER
        
        #--Meteoro vs. Jogador--#
        colisoes_jogador_meteoro = pygame.sprite.spritecollide(self.player, self.meteors, True)
        if colisoes_jogador_meteoro:
            self.vidas_jogador -= 1
            if self.vidas_jogador <= 0:
                self.estado_atual = ESTADO_GAME_OVER

        #--Satélite vs. Jogador--#
        colisoes_jogador_satelite = pygame.sprite.spritecollide(self.player, self.satelite, True)
        if colisoes_jogador_satelite:
            self.vidas_jogador -= 1
            if self.vidas_jogador <= 0:
                self.estado_atual = ESTADO_GAME_OVER

        #--Bônus de pontos por limpar a tela. Aumenta a velocidade--#
        if not self.enemies:
            self.score += 1000
            self.velocidade_inimigos_x *= 1.1
            self.player.rect.centerx = LARGURA_TELA / 2 
            self.gerar_inimigos()

    def update_inimigos(self):
        #--Atualiza a posição de todos os inimigos como um bloco único e verifica as bordas.--#
        atingiu_borda = False
        for inimigo in self.enemies:
            inimigo.rect.x += self.velocidade_inimigos_x
            if inimigo.rect.right >= LARGURA_TELA or inimigo.rect.left <= 0:
                atingiu_borda = True

        if atingiu_borda:
            self.velocidade_inimigos_x *= -1
            for inimigo in self.enemies:
                inimigo.rect.y += DESCIDA_INIMIGOS
        
        # Esta verificação agora acontece a cada frame, para qualquer inimigo
        for inimigo in self.enemies:
            if inimigo.rect.bottom >= ALTURA_TELA:
                self.estado_atual = ESTADO_GAME_OVER
                #self.tocar_musica_game_over()
                return # Sai da função para evitar erros

    def draw_jogo(self):
        #--Renderiza todos os elementos visuais da partida (background, sprites, placar, vidas).--#
        self.tela.blit(self.game_background_img, (0, 0))
        self.all_sprites.draw(self.tela)
        texto_placar = f"Score: {self.score}"; self.draw_text(texto_placar, 22, COR_BRANCO, LARGURA_TELA / 2, 10)
        self.draw_vidas()
        pygame.display.flip()
        self.relogio.tick(FPS)

    def draw_game_over(self):
        #--Renderiza os elementos visuais da tela de Game Over (textos, pontuação final).--#
        self.tela.blit(self.game_background_img, (0, 0))
        self.draw_text("GAME OVER", 64, COR_TITULO, LARGURA_TELA / 2, ALTURA_TELA / 4)
        texto_score_final = f"Score final: {self.score}"
        self.draw_text(texto_score_final, 32, COR_BRANCO, LARGURA_TELA / 2, ALTURA_TELA / 2)
        self.draw_text("Pressione ENTER para jogar novamente", 22, COR_INSTRUCAO, LARGURA_TELA / 2, ALTURA_TELA * 3 / 4)
        pygame.display.flip()

    def draw_vidas(self):
        #--Desenha os ícones de vida restantes do jogador no canto da tela.--#
        for i in range(self.vidas_jogador):
            x = LARGURA_TELA - 30 - (i * 30) # Posição de cada ícone
            y = 10
            self.tela.blit(self.player_vida_icon, (x, y))

    def draw_text(self, texto, tamanho, cor, x, y):
        #--Função utilitária para renderizar texto com efeito de sombra na tela.--#
        fonte = pygame.font.SysFont(NOME_FONTE, tamanho)
        superficie_sombra = fonte.render(texto, True, COR_SOMBRA); rect_sombra = superficie_sombra.get_rect()
        rect_sombra.midtop = (x + OFFSET_SOMBRA, y + OFFSET_SOMBRA); self.tela.blit(superficie_sombra, rect_sombra)
        superficie_texto = fonte.render(texto, True, cor); rect_texto = superficie_texto.get_rect()
        rect_texto.midtop = (x, y); self.tela.blit(superficie_texto, rect_texto)

    def checar_tiro_inimigo(self):
        #--Verifica, baseado em um temporizador aleatório, se um inimigo deve atirar.--#
        agora = pygame.time.get_ticks()
        if agora - self.ultimo_tiro_inimigo > self.intervalo_tiro_inimigo and self.enemies:
            self.ultimo_tiro_inimigo = agora
            self.intervalo_tiro_inimigo = random.randint(1000, 3000)
            atirador = random.choice(self.enemies.sprites())
            laser = EnemyLaser(atirador.rect.centerx, atirador.rect.bottom)
            self.all_sprites.add(laser); self.enemy_lasers.add(laser)

    def gerar_meteoro(self):
        #--Cria uma nova instância de Meteoro e a adiciona aos grupos.--#
        meteoro = Meteor()
        self.all_sprites.add(meteoro)
        self.meteors.add(meteoro)

    def checar_geracao_meteoro(self):
        #--Verifica se está na hora de gerar um novo meteoro.--#
        agora = pygame.time.get_ticks()
        if agora - self.ultimo_meteoro > self.intervalo_meteoro:
            self.ultimo_meteoro = agora
            self.intervalo_meteoro = random.randint(1000, 4000) # Sorteia o próximo intervalo
            self.gerar_meteoro()
        
    def gerar_satelite(self):
        #--Cria uma nova instância de Satelite e a adiciona aos grupos."""
        satelite = Satelite()
        self.all_sprites.add(satelite)
        self.satelite.add(satelite)

    def checar_geracao_satelite(self):
        #--Verifica se está na hora de gerar um novo satelite.--#
        agora = pygame.time.get_ticks()
        if agora - self.ultimo_satelite > self.intervalo_satelite:
            self.ultimo_satelite = agora
            self.intervalo_satelite = random.randint(1000, 4000) # Sorteia o próximo intervalo
            self.gerar_satelite()

    def tocar_musica_game_over(self):
        #--Para a música atual e toca a de Game Over.--#
        pygame.mixer.music.stop()
        caminho_musica = os.path.join(os.path.dirname(__file__), '..', 'assets', 'sound', 'Score.mp3')
        pygame.mixer.music.load(caminho_musica)
        pygame.mixer.music.play(loops=-1)  
