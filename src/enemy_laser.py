#--Biblioteca--#
import pygame
import os
from src.settings import VELOCIDADE_LASER_INIMIGO, ALTURA_TELA, LARGURA_LASER, ALTURA_LASER

class EnemyLaser(pygame.sprite.Sprite):
    def __init__(self, x, y):
        #--Inicializa o objeto.--#
        super().__init__()
        
        #--Localizando o arquivo na pasta especifica e carregando a imagem--#
        nome_arquivo_imagem = 'spaceEffectsEnemy.png'
        caminho_imagem = os.path.join(os.path.dirname(__file__), '..', 'assets', 'img', nome_arquivo_imagem)
        try:
            imagem_original = pygame.image.load(caminho_imagem).convert_alpha()
            self.image = pygame.transform.scale(imagem_original, (LARGURA_LASER, ALTURA_LASER))
        except pygame.error as e:
            print(f"ERRO: Não foi possível carregar a imagem do laser inimigo em '{caminho_imagem}'")
            raise SystemExit(e)

        #--Inserindo o objeto no local especifico da tela--#
        self.rect = self.image.get_rect()
        self.rect.centerx = x
        self.rect.top = y
        
        #--Adiciona a velocidade do movimento do objeto--#
        self.velocidade_y = VELOCIDADE_LASER_INIMIGO

    def update(self):
        #--Atualiza a posição do objeto a cada frame, e o remove automaticamente se ele sair da tela--#
        self.rect.y += self.velocidade_y
        if self.rect.top > ALTURA_TELA:
            self.kill()