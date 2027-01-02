import pygame as py
import spieler
import ist_frei


def spieler_bewegen(taste):
    neu_x = spieler.spieler_x
    neu_y = spieler.spieler_y

   

    if taste == py.K_DOWN:
        neu_y += 1
    elif taste == py.K_UP:
        neu_y -= 1
    elif taste == py.K_RIGHT:
        neu_x += 1
    elif taste == py.K_LEFT:
        neu_x -= 1
    else:
        return

    frei = ist_frei.ist_frei(neu_x, neu_y)
    if frei == True:
        spieler.spieler_x = neu_x
        spieler.spieler_y = neu_y
        spieler.schritte += 1