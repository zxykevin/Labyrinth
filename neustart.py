import time
import labyrinth
import spieler

def neustart():
    
    spieler.spieler_x=labyrinth.start_x
    spieler.spieler_y=labyrinth.start_y
    spieler.startzeit=time.time()
    spieler.schritte = 0
