import pygame

print('Sistema iniciado')
pygame.init()
window = pygame.display.set_mode(size=(600, 480))
print('Sistema fechado')

print('Loop iniciado')
while True:
    # Checar todos os eventos
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()  # Fechar janela
            quit()  # Fechar o Jogo
