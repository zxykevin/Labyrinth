# Pygame Basis Beispiel
# Autor: Johannes Tümler
# Letzte Änderung: 15.12.2025
# Quelle: Code basierend auf https://dr0id.bitbucket.io/legacy/pygame_tutorial00.html 

import pygame
 
pygame.init() # Pygame initialisieren
pygame.display.set_caption("Mini Pygame-Programm") # Fenstertitel
screen = pygame.display.set_mode((300,200)) # Fenster(Größe) erzeugen

#Bild laden, z.B. um Figur darzustellen    
image1 = pygame.image.load("player.png")
x, y = 0, 0
image1.set_colorkey((255,0,255)) # Transparente Farbe festlegen
screen.blit(image1, (0,0)) # Bild in Fenster zeichnen
pygame.display.flip() # Das, was bisher ins Fenster gezeichnet wurde, anzeigen
image2 = pygame.image.load("mario.jpg").convert_alpha()
image2 = pygame.transform.scale(image2, (40, 60))
x2 = (300 - image2.get_width()) // 2
y2 = (200 - image2.get_height()) // 2
screen.blit(image2, (x2,y2))
pygame.display.flip()


# Hauptprogrammschleife
running = True
while running:
    # Pygame nutzt sogenannte "events" um Systemereignisse zu erkennen (bspw. Tastatur)
	for event in pygame.event.get():
        # Falls ein Quit-Event ausgelöst wurde (siehe Zeile 32)
		if event.type == pygame.QUIT:
            # Steuer-Variable der Hauptprogrammschleife ändern
			running = False
		elif event.type == pygame.KEYDOWN:# Falls ein Tastaturereignis ausgelöst wurde (d.h. falls eine Taste gedrückt wurde)
			screen.fill((0,0,0)) # aktuelles Bild löschen
			# Je nach Taste folgen nun unterschiedliche Aktivitäten
			if event.key == pygame.K_ESCAPE:
				pygame.event.post(pygame.event.Event(pygame.QUIT))
			elif event.key == pygame.K_DOWN:
				y += 10
			elif event.key == pygame.K_UP:
				y -= 10
			elif event.key == pygame.K_RIGHT:
				x += 10
			elif event.key == pygame.K_LEFT:
				x -= 10
			elif event.key == pygame.K_s:
				y2 += 10
			elif event.key == pygame.K_w:
				y2 -= 10
			elif event.key == pygame.K_d:
				x2 += 10
			elif event.key == pygame.K_a:
				x2 -= 10
            
            # Das Bild des Players (siehe Zeile 13) an neuer Stelle zeichnen	
			screen.blit(image1, (x,y))
			screen.blit(image2, (x2,y2))
			# das Bild nun so im Fenster anzeigen, wie es gerade gezeichnet wurde
			pygame.display.flip()
				