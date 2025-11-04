import pygame
import os



class Track:
    def __init__(self):
        self.track_image = pygame.image.load(os.path.join("assets", "track_image.png")).convert()
        self.OFF_TRACK_COLOR = (34, 177, 76)
        self.finish_line_rect = pygame.Rect(850, 635, 20, 140)




    def draw(self, screen):
        screen.blit(self.track_image, (0,0))
        pygame.draw.rect(screen, (0, 0, 255), self.finish_line_rect, 2)





