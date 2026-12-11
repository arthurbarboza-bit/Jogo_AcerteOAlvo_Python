import random as rd 
import pygame 

#Inicializando o PYGAME
pygame.init()
pygame.mixer.init()

## Configurações do ambiente da interação (tela do jogo)
LARGURA_TELA = 800
ALTURA_TELA = 600
TAMANHO_ALVO= 25
tela = pygame.display.set_mode((LARGURA_TELA, ALTURA_TELA))
pygame.display.set_caption('Acerto o alvo')

#Cores (RGB)

alvo_rect = pygame.Rect(375,275,TAMANHO_ALVO, TAMANHO_ALVO) #(x,y,largur,altura)
PRETO = (0, 0, 100)
VERMELHO = (255, 255, 0)
BRANCO = (255, 255, 255)

## Criação do loop principal
relogio = pygame.time.Clock()
rodando = True

pontos = 0
fonte = pygame.font.SysFont("bahnschrift", 35)
som_acerto = pygame.mixer.Sound("acerto.mp3")

while rodando:
    #1. Eventos

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            rodando = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            # EVENT POS
            if alvo_rect.collidepoint(event.pos):
                #CALCULA UMA NOVA POSIÇAO NO EIXO X (HORIZONTAL) ALEATORIA
                alvo_rect.x = rd.randrange(0,LARGURA_TELA-TAMANHO_ALVO)
                #CALCULA UMA NOVA POSIÇAO NO EIXO Y (ALTURA) ALEATORIA
                alvo_rect.y=rd.randrange(0,ALTURA_TELA-TAMANHO_ALVO)

                pontos += 50
                som_acerto.play()

            else:
                pontos -= 2
                if pontos < 0: pontos = 0
    #2.Lógica (jogo)

    #3.Desenho da tela 
    tela.fill(PRETO)

    pygame.draw.rect(tela,VERMELHO,alvo_rect)

    #Renderiza o texto (transforma em imagem)
    texto_ponto = fonte.render(f"pontos: {pontos}",True,BRANCO)
    # desenha o texto na tel (x,y)
    tela.blit(texto_ponto,(10,10))

    #4.Atualizações

    pygame.display.flip()
    relogio.tick(60)

pygame.quit()

