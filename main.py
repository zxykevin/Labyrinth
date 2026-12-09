import pygame as py
import time
import labyrinth
import zeichnen
import spieler_bewegen
import neustart

def main():
    py.init()
    py.display.set_caption("labyrinth")
    py.display.set_mode((1920,1080))
    
    running =True
    while running == True:
        for event in py.event.get():
            if event.type == py.QUIT:
                running = False      
main()