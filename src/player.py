#--Bibliotecas--#
import pygame
import os
from src.settings import LARGURA_JOGADOR, ALTURA_JOGADOR, LARGURA_TELA, ALTURA_TELA, VELOCIDADE_JOGADOR
from src.laser import Laser

class Player(pygame.sprite.Sprite):
    def __init__(self):
        #--Inicializa o objeto.--#
        super().__init__()
        
        #--Localizando o arquivo na pasta especifica e carregando a imagem--#
        nome_arquivo_imagem = 'spaceShips_001.png'
        caminho_imagem = os.path.join(os.path.dirname(__file__), '..', 'assets', 'img', nome_arquivo_imagem)
        imagem_original = pygame.image.load(caminho_imagem).convert_alpha()
        
        #--Redimensionando inseri o objeto para o novo tamanho local especifico da tela--#
        self.image = pygame.transform.scale(imagem_original, (LARGURA_JOGADOR, ALTURA_JOGADOR))
        self.rect = self.image.get_rect()
        self.rect.centerx = LARGURA_TELA / 2
        self.rect.bottom = ALTURA_TELA - 10

        #--Adiciona a velocidade do movimento do objeto--#
        self.velocidade = VELOCIDADE_JOGADOR

    def update(self):
        #--Criando uma lista com as teclas que estão sendo pressionadas--#
        teclas = pygame.key.get_pressed()
        if teclas[pygame.K_LEFT]:
            self.rect.x -= self.velocidade
        if teclas[pygame.K_RIGHT]:
            self.rect.x += self.velocidade

        #--Condição que mantem o objeto dentro da tela--#
        if self.rect.right > LARGURA_TELA:
            self.rect.right = LARGURA_TELA
        if self.rect.left < 0:
            self.rect.left = 0

    def shoot(self):
        # Cria um laser, passando a posição do topo e centro do objeto
        laser = Laser(self.rect.centerx, self.rect.top)
        return laser