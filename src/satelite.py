import pygame
import os
import random
from .settings import LARGURA_SATELITE, ALTURA_SATELITE, LARGURA_TELA, ALTURA_TELA

class Satelite(pygame.sprite.Sprite):
    def __init__(self):
        #--Inicializa o objeto.--#
        super().__init__()
        
        #--Localizando o arquivo na pasta especifica e carregando a imagem--#
        nome_arquivo_imagem = 'enemy_Building_001.png'
        caminho_imagem = os.path.join(os.path.dirname(__file__), '..', 'assets', 'img', nome_arquivo_imagem)
        try:
            self.imagem_original = pygame.image.load(caminho_imagem).convert_alpha()
            self.imagem_original = pygame.transform.scale(self.imagem_original, (LARGURA_SATELITE, ALTURA_SATELITE))
            self.image = self.imagem_original.copy()
        except pygame.error as e:
            print(f"ERRO: Não foi possível carregar a imagem do satelite em '{caminho_imagem}'")
            self.image = pygame.Surface((LARGURA_SATELITE, ALTURA_SATELITE))
            self.image.fill((139, 69, 19)) # Cor marrom (SaddleBrown)
        
        #--Posição, Rotação e Velocidade Aleatórias do objeto--#
        self.rect = self.image.get_rect()
        self.rect.x = random.randrange(LARGURA_TELA - self.rect.width)
        self.rect.y = random.randrange(-100, -40)
        self.velocidade_y = random.randrange(1, 4)
        self.velocidade_x = random.randrange(-2, 3)
        self.velocidade_rotacao = random.randrange(-5, 6)
        self.angulo_rotacao = 0
        self.ultima_atualizacao_rotacao = pygame.time.get_ticks()

    def update(self):
        #--Atualiza a posição e rotação do objeto a cada frame. Aplica o movimento vertical e horizontal e chama a função de rotação.--#
        self.rect.y += self.velocidade_y
        self.rect.x += self.velocidade_x
        self.rotacionar()

        if self.rect.top > ALTURA_TELA + 10 or self.rect.left < -25 or self.rect.right > LARGURA_TELA + 20:
            self.kill()

    def rotacionar(self):
        #--Gerencia a animação de rotação do sprite do objeto.--#
        agora = pygame.time.get_ticks()
        if agora - self.ultima_atualizacao_rotacao > 50: # Controla a velocidade da rotação
            self.ultima_atualizacao_rotacao = agora
            self.angulo_rotacao = (self.angulo_rotacao + self.velocidade_rotacao) % 360
            
            nova_imagem = pygame.transform.rotate(self.imagem_original, self.angulo_rotacao)
            centro_antigo = self.rect.center
            self.image = nova_imagem
            self.rect = self.image.get_rect()
            self.rect.center = centro_antigo