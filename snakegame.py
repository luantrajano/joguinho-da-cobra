import pygame
import time
import random

# Inicializa a biblioteca pygame, necessária para criar jogos
pygame.init()

# ------------------ CONFIGURAÇÕES DO JOGO ------------------
largura = 600   # largura da tela em pixels
altura = 400    # altura da tela em pixels
tamanho_celula = 20  # tamanho de cada quadradinho (cobra e comida)

# Definição de cores no formato RGB
branco = (255, 255, 255)
preto = (0, 0, 0)
verde = (0, 255, 0)
vermelho = (255, 0, 0)
azul = (50, 153, 213)

clock = pygame.time.Clock()
velocidade = 15  # velocidade da cobra (quanto maior, mais rápido)

# Cria a tela do jogo e define o título
tela = pygame.display.set_mode((largura, altura))
pygame.display.set_caption("🐍 Jogo da Cobrinha 🐍")

# ------------------ FUNÇÕES ------------------

def desenhar_cobra(tamanho, lista):
    """
    Função que desenha a cobra na tela.
    Cada elemento da lista representa uma parte do corpo (x, y).
    """
    for parte in lista:
        pygame.draw.rect(tela, verde, [parte[0], parte[1], tamanho, tamanho])

def mensagem(texto, cor, tamanho, posicao):
    """
    Exibe um texto na tela.
    """
    fonte = pygame.font.SysFont(None, tamanho)
    msg = fonte.render(texto, True, cor)
    tela.blit(msg, posicao)

def jogo():
    # ------------------ ESTADO INICIAL ------------------
    # Correção: usar // para garantir número inteiro em pixels
    x = largura // 2
    y = altura // 2

    x_mudanca = 0
    y_mudanca = 0

    corpo_cobra = []
    tamanho_cobra = 1

    # Correção: alinhar a comida à grade de células
    comida_x = random.randrange(0, largura - tamanho_celula, tamanho_celula)
    comida_y = random.randrange(0, altura - tamanho_celula, tamanho_celula)

    fim_jogo = False

    # ------------------ LOOP PRINCIPAL ------------------
    while not fim_jogo:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                fim_jogo = True
            if event.type == pygame.KEYDOWN:
                # Correção: impedir reversão imediata de direção (bug de auto-colisão)
                if event.key == pygame.K_LEFT and x_mudanca == 0:
                    x_mudanca = -tamanho_celula
                    y_mudanca = 0
                elif event.key == pygame.K_RIGHT and x_mudanca == 0:
                    x_mudanca = tamanho_celula
                    y_mudanca = 0
                elif event.key == pygame.K_UP and y_mudanca == 0:
                    y_mudanca = -tamanho_celula
                    x_mudanca = 0
                elif event.key == pygame.K_DOWN and y_mudanca == 0:
                    y_mudanca = tamanho_celula
                    x_mudanca = 0

        x += x_mudanca
        y += y_mudanca

        if x >= largura or x < 0 or y >= altura or y < 0:
            fim_jogo = True

        tela.fill(azul)

        pygame.draw.rect(tela, vermelho, [comida_x, comida_y, tamanho_celula, tamanho_celula])

        cabeca = [x, y]
        corpo_cobra.append(cabeca)
        if len(corpo_cobra) > tamanho_cobra:
            del corpo_cobra[0]

        for parte in corpo_cobra[:-1]:
            if parte == cabeca:
                fim_jogo = True

        desenhar_cobra(tamanho_celula, corpo_cobra)

        mensagem(f"Pontuação: {tamanho_cobra - 1}", branco, 25, [10, 10])

        pygame.display.update()

        # Correção: reposicionar comida exatamente no grid
        if x == comida_x and y == comida_y:
            comida_x = random.randrange(0, largura - tamanho_celula, tamanho_celula)
            comida_y = random.randrange(0, altura - tamanho_celula, tamanho_celula)
            tamanho_cobra += 1

        clock.tick(velocidade)

    # ------------------ FIM DE JOGO ------------------
    tela.fill(preto)
    mensagem("Fim de Jogo!", vermelho, 50, [largura//3, altura//3])
    pygame.display.update()
    time.sleep(2)
    pygame.quit()
    quit()

# ------------------ EXECUÇÃO ------------------
jogo()
