import pygame

pygame.mixer.init()
media = pygame.mixer.music.load('Arctic Monkeys - Do I Wanna Know_ (Official Video)(MP3_320K).mp3')
pygame.mixer.music.play(media)
