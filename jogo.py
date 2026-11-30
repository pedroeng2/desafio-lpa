
import pygame
import sys
import random

# Inicializacao
pygame.init()

# Configuracao da tela
LARGURA = 800
ALTURA = 600
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Desafio LPA - Uninter")

# Cores
BRANCO = (255, 255, 255)
PRETO = (20, 20, 30)
AZUL = (30, 120, 255)
VERMELHO = (240, 50, 50)
VERDE = (40, 200, 100)
CINZA = (180, 180, 180)
AMARELO = (255, 220, 50)

# Fontes
fonte = pygame.font.SysFont("Arial", 36)
fonte_pequena = pygame.font.SysFont("Arial", 24)
fonte_titulo = pygame.font.SysFont("Arial", 55, bold=True)

# Estados
estado_atual = "MENU"

# Relogio
relogio = pygame.time.Clock()

# Variaveis do jogo
def reiniciar_jogo():
    global jogador, obstaculo
    global velocidade, pontuacao

    jogador = pygame.Rect(100, 450, 40, 40)
    obstaculo = pygame.Rect(800, 450, 45, 45)

    velocidade = 6
    pontuacao = 0

reiniciar_jogo()

# Funcao para escrever textos
def escrever(texto, fonte_usada, cor, x, y):
    imagem = fonte_usada.render(texto, True, cor)
    tela.blit(imagem, (x, y))

# Loop principal
while True:

    # Eventos
    for evento in pygame.event.get():

        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if evento.type == pygame.KEYDOWN:

            if estado_atual == "MENU":
                if evento.key == pygame.K_RETURN:
                    estado_atual = "JOGANDO"

            elif estado_atual in ["VITORIA", "DERROTA"]:
                if evento.key == pygame.K_RETURN:
                    reiniciar_jogo()
                    estado_atual = "JOGANDO"

                elif evento.key == pygame.K_ESCAPE:
                    estado_atual = "MENU"

    # MENU
    if estado_atual == "MENU":

        tela.fill(PRETO)

        escrever("DESAFIO LPA", fonte_titulo, AZUL, 240, 130)
        escrever("Desvie dos obstaculos!", fonte, BRANCO, 250, 220)

        escrever("CONTROLES:", fonte_pequena, AMARELO, 320, 310)
        escrever("Setas ou WASD - Movimentar", fonte_pequena, BRANCO, 270, 345)
        escrever("ENTER - Iniciar jogo", fonte_pequena, BRANCO, 290, 380)

        escrever("Alcance 10 pontos para vencer!", fonte_pequena, VERDE, 250, 440)

    # JOGO
    elif estado_atual == "JOGANDO":

        tela.fill(BRANCO)

        # Movimentacao
        teclas = pygame.key.get_pressed()

        if teclas[pygame.K_LEFT] or teclas[pygame.K_a]:
            jogador.x -= 5

        if teclas[pygame.K_RIGHT] or teclas[pygame.K_d]:
            jogador.x += 5

        if teclas[pygame.K_UP] or teclas[pygame.K_w]:
            jogador.y -= 5

        if teclas[pygame.K_DOWN] or teclas[pygame.K_s]:
            jogador.y += 5

        # Limites
        jogador.x = max(0, min(jogador.x, LARGURA - jogador.width))
        jogador.y = max(0, min(jogador.y, ALTURA - jogador.height))

        # Movimento do obstaculo
        obstaculo.x -= velocidade

        # Novo obstaculo
        if obstaculo.right < 0:
            obstaculo.x = LARGURA + random.randint(0, 200)
            obstaculo.y = random.randint(100, 500)
            pontuacao += 1
            velocidade += 0.4

        # Chao
        pygame.draw.line(tela, PRETO, (0, 520), (800, 520), 4)

        # Desenhos
        pygame.draw.rect(tela, AZUL, jogador)
        pygame.draw.rect(tela, VERMELHO, obstaculo)

        # Pontuacao
        escrever("Pontuacao: " + str(pontuacao), fonte, PRETO, 20, 20)

        # Instrucoes
        escrever("Desvie dos blocos vermelhos!", fonte_pequena, PRETO, 20, 65)

        # Colisao
        if jogador.colliderect(obstaculo):
            estado_atual = "DERROTA"

        # Vitoria
        if pontuacao >= 10:
            estado_atual = "VITORIA"

    # TELA DE VITORIA
    elif estado_atual == "VITORIA":

        tela.fill(VERDE)

        escrever("PARABENS!", fonte_titulo, BRANCO, 285, 190)
        escrever("Voce venceu o desafio!", fonte, BRANCO, 245, 270)
        escrever("ENTER - Jogar novamente", fonte_pequena, BRANCO, 275, 350)
        escrever("ESC - Voltar ao menu", fonte_pequena, BRANCO, 290, 390)

    # TELA DE DERROTA
    elif estado_atual == "DERROTA":

        tela.fill(VERMELHO)

        escrever("GAME OVER!", fonte_titulo, BRANCO, 260, 190)
        escrever("Voce colidiu com um obstaculo!", fonte_pequena, BRANCO, 210, 270)
        escrever("ENTER - Tentar novamente", fonte_pequena, BRANCO, 270, 350)
        escrever("ESC - Voltar ao menu", fonte_pequena, BRANCO, 290, 390)

    # Atualizacao
    pygame.display.flip()
    relogio.tick(60)
