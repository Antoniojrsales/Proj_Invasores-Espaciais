#--Bibliotecas--#
import pygame
import os
from src.settings import LARGURA_INIMIGO, ALTURA_INIMIGO

class Enemy(pygame.sprite.Sprite):
    def __init__(self, x, y):
        #--Inicializa o objeto--#
        super().__init__()
        
        #--Localizando o arquivo na pasta especifica e carregando a imagem--#
        nome_arquivo_imagem = 'enemy_ufo.png'
        caminho_imagem = os.path.join(os.path.dirname(__file__), '..', 'assets', 'img', nome_arquivo_imagem)
        try:
            imagem_original = pygame.image.load(caminho_imagem).convert_alpha()
            self.image = pygame.transform.scale(imagem_original, (LARGURA_INIMIGO, ALTURA_INIMIGO))
        except pygame.error as e:
            print(f"ERRO: Não foi possível carregar a imagem do inimigo em '{caminho_imagem}'")
            raise SystemExit(e)

        #--Define o retângulo (rect) do objeto, e posiciona o objeto nas coordenadas x e y que foram passadas.--#
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y