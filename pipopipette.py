from graphics import *

NB_CASES_X = 6
NB_CASES_Y = 4

TAILLE_CASE = 120

EPAISSEUR_TRAIT=4

L,H = TAILLE_CASE*NB_CASES_X, TAILLE_CASE*NB_CASES_Y

JOUEUR_1 = 0
JOUEUR_2 = 1
COULEUR_JOUEUR = [bleu,rouge]

MUR = noir
RIEN = obtenir_couleur(240,240,240)
FOND = blanc

GAUCHE=0
HAUT=1
DROITE=2
BAS=3

def creer_jeu():
    """ Jeu est un tableau de NB_CASE_X x NB_CASES_Y cases
        chaque case est représentée par une liste de la forme [couleur_remplissage,[couleur_segment_gauche,couleur_segment_haut,couleur_segment_droite,couleur_segment_bas]]
    """
    J = []
    for i in range(NB_CASES_X):
        colonne = []
        for j in range(NB_CASES_Y):
            colonne.append([FOND,[RIEN,RIEN,RIEN,RIEN]])
        J.append(colonne)

    # Change la couleur du bord en MUR
    for i in range(NB_CASES_X):
        J[i][0][1][BAS] = MUR          # bord du bas
        J[i][NB_CASES_Y-1][1][HAUT]=MUR      # bord du haut
    for j in range(NB_CASES_Y):
        J[0][j][1][GAUCHE] = MUR          # bord de gauche
        J[NB_CASES_X-1][j][1][DROITE]=MUR      # bord de droite
    return J

def poser_segment(J,segment,joueur):
    """ Pose le segment (tuple de deux case) et renvoie le nombre de cases coloriées """
    case1,case2 = segment
    i1,j1=case1
    i2,j2=case2

    if i1<i2:   # Case1 est à gauche de case2
        mettre_a_jour_segment(J,case1,joueur,DROITE)
        mettre_a_jour_segment(J,case2,joueur,GAUCHE)
    elif j1>j2:   # Case1 est au dessus de case2
        mettre_a_jour_segment(J,case1,joueur,BAS)
        mettre_a_jour_segment(J,case2,joueur,HAUT)
    elif i1>i2:   # Case1 est à droite de case2
        mettre_a_jour_segment(J,case1,joueur,GAUCHE)
        mettre_a_jour_segment(J,case2,joueur,DROITE)
    elif j1<j2:   # Case1 est en dessous de case2
        mettre_a_jour_segment(J,case1,joueur,HAUT)
        mettre_a_jour_segment(J,case2,joueur,BAS)

    mettre_a_jour_remplissage(J,case1,joueur)
    mettre_a_jour_remplissage(J,case2,joueur)

    nb_case_remplies = 0
    if J[i1][j1][0] == COULEUR_JOUEUR[joueur]:
        nb_case_remplies += 1
    if J[i2][j2][0] == COULEUR_JOUEUR[joueur]:
        nb_case_remplies += 1
    return nb_case_remplies

def mettre_a_jour_segment(J,case,joueur,direction):
    """ Attribue le segment de la case donnée dans la direction donnée au joueur donné """
    i,j=case
    J[i][j][1][direction]=COULEUR_JOUEUR[joueur]

def mettre_a_jour_remplissage(J,case,joueur):
    """ Remplie la case par la couleur du joueur si la case doit être remplie """
    est_remplie = True
    i,j=case
    for couleur in J[i][j][1]:
        if couleur == RIEN:
            est_remplie = False
    if est_remplie:
        J[i][j][0]=COULEUR_JOUEUR[joueur]

def adversaire(joueur):
    if joueur == JOUEUR_1:
        return JOUEUR_2
    return JOUEUR_1

def jeu_fini(J):
    for i in range(NB_CASES_X):
        for j in range(NB_CASES_Y):
            if J[i][j][0]==FOND:
                return False
    return True

""" INTERFACE GRAPHIQUE """
init_fenetre(L,H,"Pipopipette")
affiche_auto_off()

def grille_vers_fenetre(i,j):
    return i*TAILLE_CASE,j*TAILLE_CASE

def fenetre_vers_grille(x,y):
    return x//TAILLE_CASE,y//TAILLE_CASE


def centre_case(case):
    i,j=case
    x,y=grille_vers_fenetre(i,j)
    return x+TAILLE_CASE//2,y+TAILLE_CASE//2

def obtenir_segment_valide(J):
    """ Renvoie le segment selectionné (un tuple de deux cases dont le segment est la frontiere) par l'utilisateur ou None si le segment choisi ne peut pas être colorié """
    clic=wait_clic()
    x,y= clic
    i,j = fenetre_vers_grille(x,y)
    cases_adjacentes = [None]*4
    cases_adjacentes[GAUCHE]=(i-1,j)
    cases_adjacentes[HAUT]=(i,j+1)
    cases_adjacentes[DROITE]=(i+1,j)
    cases_adjacentes[BAS]=(i,j-1)
    case_plus_proche=cases_adjacentes[GAUCHE]
    direction_plus_proche=GAUCHE


    for direction in [GAUCHE,HAUT,DROITE,BAS]:
        case_adjacente = cases_adjacentes[direction]
        if distance(centre_case(case_adjacente),clic)<distance(centre_case(case_plus_proche),clic):
            case_plus_proche=case_adjacente
            direction_plus_proche=direction

    i_pp,j_pp = case_plus_proche
    if not(0<=i_pp<NB_CASES_X and 0<=j_pp<NB_CASES_Y):       # le segment est sur le bord on renvoie None
        return None
    if J[i][j][1][direction_plus_proche]!=RIEN:         # le segment est déjà rempli
        return None
    return (i,j),case_plus_proche


def afficher_case(J,i,j):
    x1,y1 = grille_vers_fenetre(i,j)
    x2,y2 = x1+TAILLE_CASE,y1+TAILLE_CASE

    couleur_case=J[i][j][0]
    if couleur_case!=RIEN:
        affiche_rectangle_plein((x1,y1),(x2,y2),couleur_case)

    couleur=J[i][j][1]
    # Segment gauche
    affiche_ligne( (x1,y1),(x1,y2),couleur[GAUCHE],EPAISSEUR_TRAIT )
    # Segment haut
    affiche_ligne( (x1,y2),(x2,y2),couleur[HAUT],EPAISSEUR_TRAIT )
    # Segment droit
    affiche_ligne( (x2,y2),(x2,y1),couleur[DROITE],EPAISSEUR_TRAIT )
    # Segment bas
    affiche_ligne( (x1,y1),(x1,y1),couleur[BAS],EPAISSEUR_TRAIT )


def afficher_bord(joueur):
    """ Affiche le bord de la fenetre de la couleur du joueur actif """
    affiche_rectangle( (0,0),(L,H),COULEUR_JOUEUR[joueur],EPAISSEUR_TRAIT)

def afficher_jeu(J,joueur_actif):
    remplir_fenetre(FOND)
    for i in range(NB_CASES_X):
        for j in range(NB_CASES_Y):
            afficher_case(J,i,j)
    afficher_bord(joueur_actif)
    affiche_tout()

def afficher_score(score):
    print("Partie terminée")
    print("joueur 1 : "+str(score[JOUEUR_1]))
    print("joueur 2 : "+str(score[JOUEUR_2]))

def lancer_jeu():
    J = creer_jeu()
    joueur_actif = JOUEUR_1
    score=[0,0]
    afficher_jeu(J,joueur_actif)

    while not(jeu_fini(J)):
        segment=obtenir_segment_valide(J)
        if segment!=None:
            nb_cases_coloriees = poser_segment(J,segment,joueur_actif)
            score[joueur_actif]+=nb_cases_coloriees
            if nb_cases_coloriees==0:
                joueur_actif=adversaire(joueur_actif)
        afficher_jeu(J,joueur_actif)
    afficher_score(score)
    attendre_echap()

lancer_jeu()





