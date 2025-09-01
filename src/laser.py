#--Bibliotecas--#
import pygame
import os
from .settings import VELOCIDADE_LASER, LARGURA_TELA, LARGURA_LASER, ALTURA_LASER

class Laser(pygame.sprite.Sprite):
    def __init__(self, x, y):
        #--Inicializa o objeto--#
        super().__init__()
        
       #--Localizando o arquivo na pasta especifica e carregando a imagem--#
        nome_arquivo_imagem = 'spaceEffectsplayer1.png' 
        caminho_imagem = os.path.join(os.path.dirname(__file__), '..', 'assets', 'img', nome_arquivo_imagem)
        try:
            imagem_original = pygame.image.load(caminho_imagem).convert_alpha()
            self.image = pygame.transform.scale(imagem_original, (LARGURA_LASER, ALTURA_LASER))
        except pygame.error as e:
            print(f"ERRO: Não foi possível carregar a imagem do laser em '{caminho_imagem}'")
            raise SystemExit(e)

        #--Define o retângulo (rect) do objeto, e posiciona o objeto nas coordenadas x e y que foram passadas.--#
        self.rect = self.image.get_rect()
        self.rect.centerx = x
        self.rect.bottom = y
        
        #--Adiciona a velocidade do movimento do objeto--#
        self.velocidade_y = -VELOCIDADE_LASER

    def update(self):
        #--Move o objeto para cima e destroi o objeto se ele sair do topo da tela--#
        self.rect.y += self.velocidade_y
        if self.rect.bottom < 0:
            self.kill()