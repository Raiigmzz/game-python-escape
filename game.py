import pygame
import random
import sys

pygame.init()

# tela
WIDTH, HEIGHT = 600, 400
tela = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("ESCAPE GAME")

# cores
BRANCO = (255, 255, 255)
AZUL = (0, 0, 255)
VERMELHO = (255, 0, 0)
PRETO = (0, 0, 0)

# player
player = pygame.Rect(250, 300, 50, 50)
velocidade = 5

# inimigo
obs = pygame.Rect(random.randint(0, 550), -100, 50, 50)
vel_obs = 5

# tempo
clock = pygame.time.Clock()
tempo_limite = 15  # segundos

# fonte
fonte = pygame.font.SysFont(None, 30)

def desenhar_texto(texto, x, y):
    img = fonte.render(texto, True, BRANCO)
    rect = img.get_rect(center=(x, y))
    tela.blit(img, rect)

def menu():
    while True:
        tela.fill(PRETO)

        desenhar_texto("ESCAPE GAME", 300, 100)
        desenhar_texto("Setas esquerda e direita para mover", 300, 160)
        desenhar_texto("Desvie do inimigo!", 300, 200)
        desenhar_texto("Sobreviva 15 segundos para vencer", 300, 240)
        desenhar_texto("Enter para começar", 300, 300)

        pygame.display.update()

        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if e.type == pygame.KEYDOWN:
                if e.key == pygame.K_RETURN:
                    return

def game():
    inicio = pygame.time.get_ticks()
    global obs

    while True:
        tela.fill(BRANCO)

        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        teclas = pygame.key.get_pressed()

        # movimento
        if teclas[pygame.K_LEFT]:
            player.x -= velocidade
        if teclas[pygame.K_RIGHT]:
            player.x += velocidade

        # limites
        if player.x < 0:
            player.x = 0
        if player.x > WIDTH - 50:
            player.x = WIDTH - 50

        # inimigo
        obs.y += vel_obs
        if obs.y > HEIGHT:
            obs.y = 0
            obs.x = random.randint(0, 550)

        # derrota do jogador
        if player.colliderect(obs):
            tela_final("VOCÊ PERDEU!")
            return
        # tempo (VITÓRIA)
        tempo = (pygame.time.get_ticks() - inicio) / 1000
        if tempo >= tempo_limite:
            tela_final("VOCÊ VENCEU!")
            return

        # desenho
        pygame.draw.rect(tela, AZUL, player)
        pygame.draw.rect(tela, VERMELHO, obs)

        desenhar_texto(f"Tempo: {int(tempo)}", 10, 10)

        pygame.display.update()
        clock.tick(60)

def tela_final(mensagem):
    while True:
        tela.fill(PRETO)

        desenhar_texto(mensagem, 300, 180)
        desenhar_texto("Pressione R para voltar ao menu", 300, 240)

        pygame.display.update()

        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if e.type == pygame.KEYDOWN:
                if e.key == pygame.K_r:
                    return

# loop principal
while True:
    menu()
    game()