import pygame as py

def spieler_zeichnen(bildschirm):
    image2 = py.image.load("mario.jpg").convert_alpha()
    image2 = py.transform.scale(image2, (40, 60))
    x2 = (300 - image2.get_width()) // 2
    y2 = (200 - image2.get_height()) // 2
    bildschirm.blit(image2, (x2,y2))
