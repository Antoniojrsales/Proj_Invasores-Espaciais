#--Bibliotecas--#
import pygame
import os
from .settings import TITULO_JOGO, LARGURA_TELA, ALTURA_TELA, COR_TITULO, COR_INSTRUCAO, FPS

class Menu:
    def __init__(self, game):
        #--Inicializa o objeto--#
        self.game = game
        self.rodando_menu = True

    def run(self):
        #--Localizando o arquivo na pasta especifica e carregando a musica--#
        caminho_musica = os.path.join(os.path.dirname(__file__), '..', 'assets', 'sound', 'Menu.mp3')
        pygame.mixer.music.load(caminho_musica)
        pygame.mixer.music.play(loops=-1)
        
        #--Executa o loop principal da tela de menu. Inicia a música, gerencia os frames (eventos e desenho) e aguarda a ação do jogador.--#
        while self.rodando_menu:
            self.game.relogio.tick(FPS)
            self.eventos()
            self.draw()
        
        return self.game.rodando_app

    def eventos(self):
        #--Processa as entradas do usuário (teclado, fechar janela) na tela de menu.--#
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                self.rodando_menu = False
                self.game.rodando_app = False
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_RETURN:
                    self.rodando_menu = False

    def draw(self):
        #--Desenha todos os elementos visuais da tela de menu a cada frame.--#
        self.game.tela.blit(self.game.menu_background_img, (0, 0))
        self.game.draw_text(TITULO_JOGO, 64, COR_TITULO, LARGURA_TELA / 2, ALTURA_TELA / 4)
        self.game.draw_text("Pressione ENTER para começar", 22, COR_INSTRUCAO, LARGURA_TELA / 2, ALTURA_TELA / 2)
        pygame.display.flip()