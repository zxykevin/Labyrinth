import labyrinth


def ist_frei(neu_x, neu_y):
    karte = labyrinth.labyrinth

    if karte[neu_y][neu_x] == 1:
        frei = False
    else:
        frei = True

    return frei