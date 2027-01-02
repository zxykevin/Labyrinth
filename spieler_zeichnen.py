import pygame as py
import labyrinth
import spieler

def spieler_zeichnen(bildschirm):
    pixel_size = labyrinth.pixel_size
    image2 = py.image.load("player.png").convert_alpha()
    image2 = py.transform.scale(image2, (pixel_size, pixel_size))

    x = spieler.spieler_x * pixel_size
    y = spieler.spieler_y * pixel_size
    
    bildschirm.blit(image2, (x,y))
