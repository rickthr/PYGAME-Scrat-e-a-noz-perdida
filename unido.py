import pygame
from pygame.locals import *
from sys import exit
import os
import random
import sys

pygame.init()
pygame.mixer.init()

LARGURA = 1280
ALTURA = 720
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("SCRAT E A NOZ PERDIDA")

clock = pygame.time.Clock()

def resource_path(relative_path):
    
    try:
        
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)

ESTADO_CAPA = 0
ESTADO_MENU = 1
ESTADO_HISTORIA_INICIAL = 2
ESTADO_FASE1 = 3
ESTADO_TRANSICAO = 4
ESTADO_TELA_PRE_FASE2 = 5
ESTADO_FASE2 = 6
ESTADO_HISTORIA_FINAL = 7

estado_jogo = ESTADO_CAPA

primeira_vez_fase2 = True 

tempo_capa = pygame.time.get_ticks()
DURACAO_CAPA = 5000

historia_atual = 1
TOTAL_HISTORIAS_INICIAL = 7

fase1_fase = 1
fase1_velocidade_obstaculo = 5
fase1_velocidade_scrat = 7
fase1_em_pausa = True
fase1_tempo_inicio_fase = pygame.time.get_ticks()
DURACAO_PAUSA = 3000
fase1_mostrando_fase = False
fase1_tempo_mostrando_fase = 0
DURACAO_FASE_TELA = 3000
fase1_mostrando_atingido = False
fase1_tempo_atingido = 0
DURACAO_ATINGIDO = 3000
fase1_tempo_inicio = pygame.time.get_ticks()
fase1_duracao_fases = {1: 18, 2: 12, 3: 10, 4: 10, 5: 5}

fase2_pontos = 0
fase2_velocidade = 10
fase2_colidiu = False

fonte = pygame.font.SysFont(None, 80)
fonte_contador = pygame.font.SysFont(None, 50)

try:
    capa = pygame.transform.scale(pygame.image.load(resource_path("assets/capa.png")).convert_alpha(), (LARGURA, ALTURA))
    hist1 = pygame.image.load(resource_path("assets/história1.png")).convert_alpha()
    hist2 = pygame.image.load(resource_path("assets/história2.png")).convert_alpha()
    hist3 = pygame.image.load(resource_path("assets/história3.png")).convert_alpha()
    hist4 = pygame.image.load(resource_path("assets/história4.png")).convert_alpha()
    hist5 = pygame.image.load(resource_path("assets/história5.png")).convert_alpha()
    hist6 = pygame.image.load(resource_path("assets/história6.png")).convert_alpha()
    hist7 = pygame.image.load(resource_path("assets/história7.png")).convert_alpha()
    hist8 = pygame.image.load(resource_path("assets/história8.png")).convert_alpha()
    hist9 = pygame.image.load(resource_path("assets/história9.png")).convert_alpha()
    hist10 = pygame.image.load(resource_path("assets/história10.png")).convert_alpha()

    fase1_img = pygame.transform.scale(pygame.image.load(resource_path("assets/fase1.png")).convert_alpha(), (LARGURA, ALTURA))
    fase2_img = pygame.transform.scale(pygame.image.load(resource_path("assets/fase2.png")).convert_alpha(), (LARGURA, ALTURA))
    fase3_img = pygame.transform.scale(pygame.image.load(resource_path("assets/fase3.png")).convert_alpha(), (LARGURA, ALTURA))
    fase4_img = pygame.transform.scale(pygame.image.load(resource_path("assets/fase4.png")).convert_alpha(), (LARGURA, ALTURA))
    fase5_img = pygame.transform.scale(pygame.image.load(resource_path("assets/fase5.png")).convert_alpha(), (LARGURA, ALTURA))

    atingido_img = pygame.transform.scale(pygame.image.load(resource_path("assets/derrota.png")).convert_alpha(), (LARGURA, ALTURA))
    vitoria_img = pygame.transform.scale(pygame.image.load(resource_path("assets/vitória.png")).convert_alpha(), (LARGURA, ALTURA))

    fundo_fase1 = pygame.transform.scale(pygame.image.load(resource_path("assets/fundo10.jpg")).convert_alpha(), (LARGURA, ALTURA))

    scrat_direita = pygame.transform.scale(pygame.image.load(resource_path("assets/scrapt12.png")).convert_alpha(), (80, 100))
    scrat_esquerda = pygame.transform.scale(pygame.image.load(resource_path("assets/scrapt11.png")).convert_alpha(), (80, 100))
    scrat_img = scrat_direita
    scrat_rect = scrat_img.get_rect(midbottom=(LARGURA // 2, ALTURA - 100))

    obstaculo_img = pygame.transform.scale(pygame.image.load(resource_path("assets/neve11.png")).convert_alpha(), (60, 60))
    fase1_obstaculos = []
except Exception as e:
    print(f"Erro ao carregar assets da Fase 1: {e}")
    menu_img = pygame.Surface((LARGURA, ALTURA))
    menu_img.fill((0, 100, 200))
    fonte_menu = pygame.font.SysFont(None, 80)
    texto1 = fonte_menu.render("Pressione J para Fase 1", True, (255, 255, 255))
    texto2 = fonte_menu.render("Pressione G para Fase 2", True, (255, 255, 255))
    menu_img.blit(texto1, (LARGURA//2 - 300, ALTURA//2 - 50))
    menu_img.blit(texto2, (LARGURA//2 - 300, ALTURA//2 + 50))

pasta_mae = os.path.dirname(__file__)
pasta_artes = os.path.join(pasta_mae, "artes")
pasta_efeitos_sonoros = os.path.join(pasta_mae, "efeitos sonoros")

try:
    menu_img = pygame.transform.scale(pygame.image.load(resource_path("artes/escolha.png")).convert_alpha(), (LARGURA, ALTURA))
    tela_pre_img = pygame.transform.scale(pygame.image.load(resource_path("artes/tela_pre.png")).convert_alpha(), (LARGURA, ALTURA))
except Exception as e:
    print(f"Erro ao carregar menu: {e}")
    menu_img = pygame.Surface((LARGURA, ALTURA))
    menu_img.fill((0, 100, 200))
    fonte_menu = pygame.font.SysFont(None, 80)
    texto1 = fonte_menu.render("Pressione J para Fase 1", True, (255, 255, 255))
    texto2 = fonte_menu.render("Pressione G para Fase 2", True, (255, 255, 255))
    menu_img.blit(texto1, (LARGURA//2 - 300, ALTURA//2 - 50))
    menu_img.blit(texto2, (LARGURA//2 - 300, ALTURA//2 + 50))

    tela_pre_img = pygame.Surface((LARGURA, ALTURA))
    tela_pre_img.fill((50, 50, 50))
    texto_pre = fonte_menu.render("Pressione ESPACO para continuar", True, (255, 255, 255))
    tela_pre_img.blit(texto_pre, (LARGURA//2 - 400, ALTURA//2))

try:
    esquilo_img = pygame.image.load(resource_path("artes/esquilos_corre.png")).convert_alpha()
    bola_img = pygame.image.load(resource_path("artes/bola_neve.png")).convert_alpha()
    chao_img = pygame.image.load(resource_path("artes/chao_movimenta.png")).convert_alpha()
    passaro_img = pygame.image.load(resource_path("artes/passaro.png")).convert_alpha()
    tronco_img = pygame.image.load(resource_path("artes/tronco.png")).convert_alpha()
    fundo_fase2 = pygame.image.load(resource_path("artes/fundo.jpeg")).convert()
    fundo_fase2 = pygame.transform.scale(fundo_fase2, (LARGURA, ALTURA))

    som_colisao = pygame.mixer.Sound(resource_path('efeitos sonoros/som_morte.wav'))
    som_colisao.set_volume(1)
    music_morte = pygame.mixer.Sound(resource_path('efeitos sonoros/music_morte.wav'))
    music_morte.set_volume(0.7)
    musica_loop = pygame.mixer.Sound(resource_path('efeitos sonoros/music_loop.wav'))
    musica_loop.set_volume(0.8)
    music_menu = pygame.mixer.Sound(resource_path('efeitos sonoros/music_menu.wav'))
    music_menu.set_volume(0.7)
except Exception as e:
    print(f"Erro ao carregar assets da Fase 2: {e}")

CRIAR_OBSTACULO = pygame.USEREVENT
pygame.time.set_timer(CRIAR_OBSTACULO, 1000)


class Esquilo(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.esquilo_morto = pygame.image.load(os.path.join(pasta_artes, 'esquilo_morto.png')).convert_alpha()
        self.esquilo_morto = pygame.transform.scale(self.esquilo_morto, (318//2.5, 237//2.5))
        self.audio_jump = pygame.mixer.Sound(resource_path('efeitos sonoros/jump.wav'))
        self.esquilo_pula = pygame.image.load(os.path.join(pasta_artes, 'jump.png')).convert_alpha()
        self.esquilo_pula = pygame.transform.scale(self.esquilo_pula, (318//2.5, 474//5))

        self.movs = []
        mov1 = esquilo_img.subsurface((0, 0, 318, 237))
        mov2 = esquilo_img.subsurface((318, 0, 318, 237))
        mov3 = esquilo_img.subsurface((0, 237, 318, 237))
        mov4 = esquilo_img.subsurface((318, 237, 318, 237))

        self.movs.append(pygame.transform.scale(mov1, (318//2.5, 237//2.5)))
        self.movs.append(pygame.transform.scale(mov2, (318//2.5, 237//2.5)))
        self.movs.append(pygame.transform.scale(mov3, (318//2.5, 237//2.5)))
        self.movs.append(pygame.transform.scale(mov4, (318//2.5, 237//2.5)))

        self.indice = 0
        self.image = self.movs[self.indice]
        self.rect = self.image.get_rect()
        self.posi = 570
        self.rect.center = (300, self.posi)
        self.pulo = False
        self.velocidade_y = 0
        self.gravidade = 1.2
        self.forca_pulo = -22
        self.mask = pygame.mask.from_surface(self.image)

    def pular(self):
        if not self.pulo:
            self.pulo = True
            self.velocidade_y = self.forca_pulo
            self.audio_jump.play()

    def update(self):
        if self.pulo:
            self.velocidade_y += self.gravidade
            self.rect.y += self.velocidade_y
            self.image = self.esquilo_pula

            if self.rect.centery >= self.posi:
                self.rect.centery = self.posi
                self.velocidade_y = 0
                self.pulo = False
        else:
            self.rect.centery = self.posi
            self.indice += 0.5
            if self.indice >= len(self.movs):
                self.indice = 0
            self.image = self.movs[int(self.indice)]

        self.mask = pygame.mask.from_surface(self.image)


class Obstaculos(pygame.sprite.Sprite):
    def __init__(self, image, y):
        super().__init__()
        self.image = image
        self.rect = self.image.get_rect()
        self.rect.x = LARGURA
        self.rect.y = y
        self.mask = pygame.mask.from_surface(self.image)

    def update(self):
        self.rect.x -= fase2_velocidade
        if self.rect.right < 0:
            self.kill()
        self.mask = pygame.mask.from_surface(self.image)


class Tronco(Obstaculos):
    def __init__(self):
        self.troncos = []
        for i in range(5):
            tronco = tronco_img.subsurface((i*256, 0, 256, 214))
            self.troncos.append(pygame.transform.scale(tronco, (256//2, 214//2)))

        self.indice = 0
        img = self.troncos[self.indice]
        super().__init__(img, 500)

    def update(self):
        self.rect.x -= fase2_velocidade
        self.indice += 0.2
        if self.indice >= len(self.troncos):
            self.indice = 0
        self.image = self.troncos[int(self.indice)]
        if self.rect.x < 0:
            self.kill()
        self.mask = pygame.mask.from_surface(self.image)


class Passaro(Obstaculos):
    def __init__(self):
        self.voos = []
        mto_voos = [(0, 0), (424, 0), (0, 365), (424, 365), (0, 730), (424, 730)]
        for x, y in mto_voos:
            voo = passaro_img.subsurface((x, y, 424, 365))
            self.voos.append(pygame.transform.scale(voo, (424//3.5, 365//3.5)))

        self.indice = 0
        img = self.voos[self.indice]
        y = random.choice([450, 400, 350])
        super().__init__(img, y)

    def update(self):
        self.rect.x -= fase2_velocidade
        self.indice += 0.2
        if self.indice >= len(self.voos):
            self.indice = 0
        self.image = self.voos[int(self.indice)]
        if self.rect.x < 0:
            self.kill()
        self.mask = pygame.mask.from_surface(self.image)


class Bolaneve(Obstaculos):
    def __init__(self):
        self.bolas = []
        for i in range(4):
            bola = bola_img.subsurface((0, i*258, 438, 258))
            self.bolas.append(pygame.transform.scale(bola, (438//3, 258//3)))

        self.indice = 0
        img = self.bolas[self.indice]
        y = random.choice([450, 400, 350])
        super().__init__(img, y)

    def update(self):
        self.rect.x -= fase2_velocidade
        self.indice += 0.2
        if self.indice >= len(self.bolas):
            self.indice = 0
        self.image = self.bolas[int(self.indice)]
        if self.rect.x < 0:
            self.kill()
        self.mask = pygame.mask.from_surface(self.image)


class GeradorObstaculos:
    def __init__(self, grupo):
        self.grupo = grupo
        self.ultimo = 0
        self.intervalo = random.randint(700, 3000)

    def update(self):
        agora = pygame.time.get_ticks()
        if agora - self.ultimo > self.intervalo:
            obstaculo = random.choice([Tronco(), Bolaneve(), Passaro()])
            self.grupo.add(obstaculo)
            self.ultimo = agora
            self.intervalo = random.randint(1000, 2100)


class Chao(pygame.sprite.Sprite):
    def __init__(self, pos_x):
        super().__init__()
        self.frames = []
        for i in range(3):
            chao = chao_img.subsurface((0, i*100, 374, 100))
            self.frames.append(pygame.transform.scale(chao, (374//1.3, 100//1.3)))

        self.indice = 0
        self.image = self.frames[self.indice]
        self.rect = self.image.get_rect()
        self.rect.y = 590
        self.rect.x = pos_x * 287

    def update(self):
        self.indice += 0.2
        if self.indice >= len(self.frames):
            self.indice = 0
        self.image = self.frames[int(self.indice)]


class Chao2(pygame.sprite.Sprite):
    def __init__(self, x):
        super().__init__()
        self.image = pygame.image.load(os.path.join(pasta_artes, "gambiarra.png")).convert_alpha()
        altura = self.image.get_height()
        self.image = pygame.transform.scale(self.image, (self.image.get_width(), int(altura * 1.3)))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = 666


artes_fase2 = pygame.sprite.Group()
obstaculos_fase2 = pygame.sprite.Group()
chao_fase2 = pygame.sprite.Group()

for i in range(1435//287):
    chao = Chao(i)
    artes_fase2.add(chao)

chao2_img = pygame.image.load(os.path.join(pasta_artes, "gambiarra.png")).convert_alpha()
largura_chao2 = chao2_img.get_width()
quantidade = (LARGURA // largura_chao2) + 2

for i in range(quantidade):
    chao2 = Chao2(i * largura_chao2)
    chao_fase2.add(chao2)

esquilo = Esquilo()
gerador = GeradorObstaculos(obstaculos_fase2)
artes_fase2.add(esquilo)


def Palavras(msg, tamanho, cor):
    fonte = pygame.font.SysFont('LuckiestGuy-Regular', tamanho, True, False)
    texto_formatado = fonte.render(msg, True, cor)
    return texto_formatado


def resetar_fase1():
    global fase1_fase, fase1_velocidade_obstaculo, fase1_em_pausa, fase1_obstaculos
    global fase1_mostrando_fase, fase1_mostrando_atingido, scrat_rect
    fase1_fase = 1
    fase1_velocidade_obstaculo = 5
    fase1_em_pausa = True
    fase1_mostrando_fase = False
    fase1_mostrando_atingido = False
    fase1_obstaculos.clear()
    scrat_rect.midbottom = (LARGURA // 2, ALTURA - 100)
    pygame.time.set_timer(CRIAR_OBSTACULO, 1000)


def resetar_fase2():
    global fase2_pontos, fase2_velocidade, fase2_colidiu
    fase2_pontos = 0
    fase2_velocidade = 10
    fase2_colidiu = False
    obstaculos_fase2.empty()
    esquilo.rect.center = (300, esquilo.posi)
    esquilo.pulo = False
    esquilo.velocidade_y = 0
    music_morte.stop()
    musica_loop.play(-1)


def iniciar_fase2():
    global estado_jogo, primeira_vez_fase2
    resetar_fase2()
    music_menu.stop()
    musica_loop.play(-1)

    if primeira_vez_fase2:
        estado_jogo = ESTADO_TELA_PRE_FASE2
        primeira_vez_fase2 = False
    else:
        estado_jogo = ESTADO_FASE2


music_menu.play(-1)

rodando = True
while rodando:
    clock.tick(45)
    tempo_atual = pygame.time.get_ticks()

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False
        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_SPACE:
                if estado_jogo == ESTADO_HISTORIA_INICIAL:
                    historia_atual += 1
                    if historia_atual > TOTAL_HISTORIAS_INICIAL:
                        estado_jogo = ESTADO_FASE1
                        resetar_fase1()
                        fase1_tempo_inicio_fase = tempo_atual
                        fase1_tempo_inicio = tempo_atual
                elif estado_jogo == ESTADO_HISTORIA_FINAL:
                    historia_atual += 1
                    if historia_atual > 10:
                        historia_atual = 0
                        estado_jogo = ESTADO_MENU
                        musica_loop.stop()
                        music_menu.play(-1)

                elif estado_jogo == ESTADO_TELA_PRE_FASE2:
                    estado_jogo = ESTADO_FASE2

            if estado_jogo == ESTADO_MENU:
                if evento.key == pygame.K_j:
                    music_menu.stop()
                    musica_loop.play(-1)
                    estado_jogo = ESTADO_HISTORIA_INICIAL
                    historia_atual = 1
                elif evento.key == pygame.K_g:
                    iniciar_fase2()

            if estado_jogo == ESTADO_FASE2:
                if evento.key in [pygame.K_SPACE, pygame.K_w, pygame.K_UP]:
                    if not fase2_colidiu:
                        esquilo.pular()
                if evento.key == pygame.K_e and fase2_colidiu:
                    resetar_fase2()

        if evento.type == CRIAR_OBSTACULO and estado_jogo == ESTADO_FASE1:
            if not fase1_em_pausa and not fase1_mostrando_fase and not fase1_mostrando_atingido:
                x = random.randint(0, LARGURA - 60)
                rect = obstaculo_img.get_rect(topleft=(x, -60))
                fase1_obstaculos.append(rect)

    tela.fill((0, 0, 0))

    if estado_jogo == ESTADO_CAPA:
        tela.blit(capa, (0, 0))
        if tempo_atual - tempo_capa >= DURACAO_CAPA:
            estado_jogo = ESTADO_MENU

    elif estado_jogo == ESTADO_MENU:
        tela.blit(menu_img, (0, 0))

    elif estado_jogo == ESTADO_HISTORIA_INICIAL:
        historias = [None, hist1, hist2, hist3, hist4, hist5, hist6, hist7]
        if historia_atual < len(historias):
            tela.blit(historias[historia_atual], (0, 0))

    elif estado_jogo == ESTADO_FASE1:
        tempo_passado = (tempo_atual - fase1_tempo_inicio) // 1000
        tempo_restante = max(0, fase1_duracao_fases.get(fase1_fase, 30) - tempo_passado)

        if fase1_mostrando_atingido:
            tela.blit(atingido_img, (0, 0))
            if tempo_atual - fase1_tempo_atingido >= DURACAO_ATINGIDO:
                fase1_mostrando_atingido = False
                fase1_mostrando_fase = True
                fase1_tempo_mostrando_fase = tempo_atual
                fase1_em_pausa = False
                resetar_fase1()
                scrat_rect.midbottom = (LARGURA // 2, ALTURA - 100)

        elif fase1_mostrando_fase:
            fases_imgs = [None, fase1_img, fase2_img, fase3_img, fase4_img, fase5_img]
            if fase1_fase < len(fases_imgs):
                tela.blit(fases_imgs[fase1_fase], (0, 0))

            if tempo_atual - fase1_tempo_mostrando_fase >= DURACAO_FASE_TELA:
                fase1_mostrando_fase = False
                fase1_em_pausa = False
                fase1_tempo_inicio = tempo_atual

        else:
            if fase1_em_pausa:
                if tempo_atual - fase1_tempo_inicio_fase >= DURACAO_PAUSA:
                    fase1_mostrando_fase = True
                    fase1_tempo_mostrando_fase = tempo_atual

            if not fase1_em_pausa and not fase1_mostrando_fase:
                if tempo_restante == 0:
                    fase1_mostrando_fase = True
                    fase1_tempo_mostrando_fase = tempo_atual
                    fase1_em_pausa = True
                    fase1_obstaculos.clear()
                    fase1_fase += 1

                    if fase1_fase > 5:
                        tela.blit(vitoria_img, (0, 0))
                        pygame.display.flip()
                        pygame.time.wait(3000)
                        historia_atual = 8
                        estado_jogo = ESTADO_HISTORIA_FINAL
                        continue
                    else:
                        velocidades = {2: (9, 500), 3: (13, 400), 4: (15, 350), 5: (17, 300)}
                        if fase1_fase in velocidades:
                            fase1_velocidade_obstaculo, timer = velocidades[fase1_fase]
                            pygame.time.set_timer(CRIAR_OBSTACULO, timer)

                    fase1_tempo_inicio = tempo_atual

            teclas = pygame.key.get_pressed()
            if not fase1_em_pausa and not fase1_mostrando_fase and not fase1_mostrando_atingido:
                if teclas[pygame.K_LEFT] or teclas[pygame.K_a]:
                    scrat_rect.x -= fase1_velocidade_scrat
                    scrat_img = scrat_esquerda
                elif teclas[pygame.K_RIGHT] or teclas[pygame.K_d]:
                    scrat_rect.x += fase1_velocidade_scrat
                    scrat_img = scrat_direita

            scrat_rect.clamp_ip(tela.get_rect())

            if not fase1_em_pausa and not fase1_mostrando_fase and not fase1_mostrando_atingido:
                for obstaculo in fase1_obstaculos:
                    obstaculo.y += fase1_velocidade_obstaculo

            fase1_obstaculos = [o for o in fase1_obstaculos if o.top < ALTURA]

            for obstaculo in fase1_obstaculos:
                if scrat_rect.colliderect(obstaculo) and not fase1_mostrando_atingido:
                    fase1_mostrando_atingido = True
                    fase1_tempo_atingido = tempo_atual


            if fase1_mostrando_atingido:
                tela.blit(atingido_img, (0, 0))

            elif fase1_mostrando_fase:
                fases_imgs = [None, fase1_img, fase2_img, fase3_img, fase4_img, fase5_img]
                tela.blit(fases_imgs[fase1_fase], (0, 0))

            else:
                tela.blit(fundo_fase1, (0, 0))
                tela.blit(scrat_img, scrat_rect)

                for obstaculo in fase1_obstaculos:
                    tela.blit(obstaculo_img, obstaculo)

                texto_contador = fonte_contador.render(str(tempo_restante), True, (0, 0, 0))
                tela.blit(texto_contador, (10, 10))


    elif estado_jogo == ESTADO_TELA_PRE_FASE2:
        tela.blit(tela_pre_img, (0, 0))

    elif estado_jogo == ESTADO_FASE2:
        tela.blit(fundo_fase2, (0, 0))

        colisao = pygame.sprite.spritecollide(esquilo, obstaculos_fase2, False, pygame.sprite.collide_mask)

        artes_fase2.draw(tela)
        obstaculos_fase2.draw(tela)
        chao_fase2.draw(tela)

        if colisao and not fase2_colidiu:
            som_colisao.play()
            fase2_colidiu = True
            esquilo.image = esquilo.esquilo_morto
            esquilo.mask = pygame.mask.from_surface(esquilo.image)

        if fase2_colidiu:
            gameover = Palavras('GAME OVER', 85, (255, 255, 0))
            tela.blit(gameover, ((LARGURA//2) - 160, (ALTURA//2) - 20))
            restart = Palavras('Pressione E para jogar novamente', 50, (255, 255, 0))
            restart2 = Palavras('ou ESC para voltar ao menu', 50, (255, 255, 0))
            tela.blit(restart, ((LARGURA//2) - 250, (ALTURA//2) + 50))
            tela.blit(restart2, ((LARGURA//2) - 250, (ALTURA//2) + 80))
            musica_loop.stop()
            music_morte.play(-1)
            if fase2_pontos % 100 == 0:
                fase2_pontos += 1
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_ESCAPE:
                    estado_jogo = ESTADO_MENU
                    music_morte.stop()
                    music_menu.play(-1)
        else:
            fase2_pontos += 1
            artes_fase2.update()
            obstaculos_fase2.update()
            gerador.update()
            txt_ponts = Palavras(f'Score:{fase2_pontos}', 65, (255, 255, 0))
            tela.blit(txt_ponts, ((LARGURA//2) - 100, (ALTURA//2) + 310))

            if fase2_pontos % 100 == 0 and not fase2_colidiu:
                if fase2_velocidade < 23:
                    fase2_velocidade += 1

    elif estado_jogo == ESTADO_HISTORIA_FINAL:
        historias = [None, None, None, None, None, None, None, None, hist8, hist9, hist10]
        if historia_atual < len(historias):
            tela.blit(historias[historia_atual], (0, 0))

    pygame.display.flip()

pygame.quit()
exit()