#!/usr/bin/env python3
"""Génère Guide_Professeur_BiathlonVMA.pdf, le guide professeur de Biathlon VMA.
Usage : python3 generer-guide-biathlonvma.py   (reportlab requis, polices Arial de macOS)

La version affichée est lue dans app/src/main/assets/www/index.html ("Version X.Y" sous le
titre) : relancer le script à chaque version.
Convention EPS : aucun tiret cadratin dans les documents générés."""
import os
import re
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, Frame, PageTemplate, Paragraph, Spacer, Table, TableStyle)

ICI = os.path.dirname(os.path.abspath(__file__))
SORTIE = os.path.join(ICI, 'Guide_Professeur_BiathlonVMA.pdf')
with open(os.path.join(ICI, 'app/src/main/assets/www/index.html'), encoding='utf-8') as f:
    VERSION = re.search(r'<p>Version ([0-9.]+)</p>', f.read()).group(1)

POL = '/System/Library/Fonts/Supplemental/'
pdfmetrics.registerFont(TTFont('F', POL + 'Arial.ttf'))
pdfmetrics.registerFont(TTFont('FB', POL + 'Arial Bold.ttf'))
pdfmetrics.registerFont(TTFont('FI', POL + 'Arial Italic.ttf'))
pdfmetrics.registerFont(TTFont('FM', POL + 'Courier New Bold.ttf'))
pdfmetrics.registerFontFamily('F', normal='F', bold='FB', italic='FI', boldItalic='FB')

ROSE = colors.HexColor('#E0457B')       # rose de l'app (#FF6B9D) assombri pour le texte sur fond blanc
ROSE_BG = colors.HexColor('#FFF0F5')
TEAL = colors.HexColor('#2A9D95')       # teal de l'app (#4ECDC4) assombri
ROUGE = colors.HexColor('#C62828')
GRIS = colors.HexColor('#555555')

corps = ParagraphStyle('corps', fontName='F', fontSize=9.3, leading=12.6, spaceAfter=4, textColor=colors.HexColor('#333333'))
puce = ParagraphStyle('puce', parent=corps, leftIndent=14, bulletIndent=3, spaceAfter=3)
titre = ParagraphStyle('titre', fontName='FB', fontSize=24, leading=28, textColor=colors.HexColor('#222222'))
sous = ParagraphStyle('sous', fontName='F', fontSize=10.5, leading=14, textColor=GRIS, spaceAfter=4)
h2 = ParagraphStyle('h2', fontName='FB', fontSize=13, leading=16, textColor=ROSE, spaceBefore=9, spaceAfter=4, keepWithNext=1)
note = ParagraphStyle('note', parent=corps, fontSize=8.8, leading=12.2)


def P(t, st=corps):
    return Paragraph(t, st)


def B(t):
    return Paragraph(t, puce, bulletText='•')


def encadre(paragraphes, bord=ROSE, fond=ROSE_BG):
    t = Table([[paragraphes]], colWidths=[170 * mm])
    t.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, -1), fond), ('BOX', (0, 0), (-1, -1), 1, bord),
                           ('LEFTPADDING', (0, 0), (-1, -1), 10), ('TOPPADDING', (0, 0), (-1, -1), 6),
                           ('BOTTOMPADDING', (0, 0), (-1, -1), 6)]))
    return t


def en_tete(canvas, doc):
    w, h = A4
    canvas.saveState()
    canvas.setFillColor(ROSE)
    canvas.rect(0, h - 5 * mm, w, 5 * mm, stroke=0, fill=1)
    canvas.rect(0, 0, w, 5 * mm, stroke=0, fill=1)
    canvas.setFont('F', 8)
    canvas.setFillColor(GRIS)
    canvas.drawRightString(w - 20 * mm, 10 * mm,
                           "Guide professeur - Biathlon VMA - version %s - page %d" % (VERSION, doc.page))
    canvas.restoreState()


def lien_apk():
    return encadre([Paragraph(
        "<b>Téléchargement de l'APK</b> (Wi-Fi, <b>avant le cours</b>) :<br/>"
        '<font name="FM" size="8.5">https://github.com/msjeps/BiathlonVMA/releases/latest/download/BiathlonVMA.apk</font><br/>'
        "Nom du fichier : <b>BiathlonVMA.apk</b>. S'installe par-dessus la version précédente : les données "
        "déjà enregistrées sont conservées.", corps)], bord=TEAL, fond=colors.HexColor('#F0FBFA'))


def contenu():
    s = []
    s.append(P("Guide professeur", titre))
    s.append(P("Biathlon VMA - application d'observation EPS (version %s)" % VERSION, sous))
    ligne = Table([['']], colWidths=[170 * mm], rowHeights=[2])
    ligne.setStyle(TableStyle([('LINEBELOW', (0, 0), (-1, -1), 1.5, TEAL)]))
    s += [ligne, Spacer(1, 4)]

    s.append(P('Présentation', h2))
    s.append(P("Biathlon VMA est une application d'observation pour les séances de <b>biathlon</b> en EPS "
               "(collège/lycée) : un élève-observateur utilise une tablette ou un smartphone pour chronométrer "
               "les courses d'un camarade et noter l'impact de ses lancers (zones atteintes) pendant la séance."))
    s.append(P("L'application fonctionne <b>entièrement hors connexion</b> : aucun accès internet n'est "
               "nécessaire pendant le cours, que ce soit sur l'APK Android ou la version web."))

    s.append(P('Installation', h2))
    s.append(P("Deux formats sont proposés sur <b>outils-eps.fr</b>. Dans les 2 cas, les données restent "
               "uniquement sur l'appareil utilisé :"))
    s.append(B("<b>Application Android (APK)</b> : à installer une fois sur les tablettes de la classe "
               "(autorisation « sources inconnues » à activer lors du premier lancement, comme pour toute APK "
               "hors Play Store). Fonctionne ensuite sans connexion, écran maintenu allumé, plein écran "
               "automatique."))
    s.append(B("<b>Version web (PWA)</b> : accessible sans installation, depuis n'importe quel navigateur sur "
               "tablettes et smartphones (Androïd ou iOS), ordinateur (PC ou Mac) ou pour un test rapide."))
    s.append(Spacer(1, 3))
    s.append(lien_apk())

    s.append(P("Déroulement d'une séance", h2))
    s.append(P("L'observateur suit un parcours guidé en 4 étapes, entièrement autonome pour l'élève :"))
    s.append(B("<b>Configuration</b> : prénom du coureur, sexe (F/G - utilisé pour appliquer le bon barème de "
               "lancers), VMA, prénom de l'observateur, classe ; choix du mode de course (<i>Durée</i> ou "
               "<i>Distance</i>) et du nombre de courses / sessions de lancer."))
    s.append(B("<b>Récapitulatif</b> : vérification des informations saisies et réorganisation de l'ordre du "
               "parcours (courses et sessions de lancer) si besoin."))
    s.append(B("<b>Déroulement</b> : chronométrage des courses et saisie des lancers en temps réel. Un bouton "
               "« Recommence la séance » permet de reprendre à zéro en cas de faux départ, sans perdre la "
               "configuration déjà saisie."))
    s.append(B("<b>Enregistrement</b> : à la fin, un CSV et un QR code sont générés pour récupérer les "
               "résultats côté professeur (voir ci-dessous). Les boutons « Nouvelle observation » (même "
               "protocole, coureur suivant) et « Nouvelle séance » (tout remettre à zéro) permettent d'enchaîner "
               "plusieurs élèves facilement."))
    s.append(P("Toute la progression est sauvegardée automatiquement (aucune perte en cas de sortie accidentelle "
               "de l'application ou de mise en veille de l'écran)."))

    s.append(P('Récupération des résultats', h2))
    s.append(B("<b>Export CSV</b> (format français : séparateur point-virgule, compatible Excel) - à "
               "télécharger directement sur l'appareil ou à copier/coller."))
    s.append(B("<b>QR code</b> - à scanner avec le téléphone du professeur pour récupérer les données sans "
               "câble ni clé USB. L'application <b>Scan EPS</b> (outils-eps.fr/scan-eps) permet de scanner "
               "plusieurs élèves à la suite dans un même tableau récapitulatif."))

    s.append(P('Accès professeur : configuration des barèmes', h2))
    s.append(P("Un accès protégé par mot de passe (menu <b>Paramètres → Configuration des barèmes</b>) permet "
               "d'adapter l'évaluation au niveau de la classe (collège ou lycée, barème UNSS, etc.) :"))
    s.append(B("Barème des courses en mode <i>Durée</i> (points selon l'écart en plots) et distance d'un plot "
               "(10 m par défaut)."))
    s.append(B("Barème des courses en mode <i>Distance</i> (points selon l'écart de vitesse en km/h)."))
    s.append(B("Barème des lancers, distinct pour filles (F) et garçons (G), zone par zone."))
    s.append(B("Mode de calcul du score de lancer final (somme, moyenne, 50% meilleurs lancers, ou meilleur "
               "lancer)."))
    s.append(B("Contenu du CSV exporté (détail course par course / lancer par lancer, ou totaux uniquement)."))
    s.append(Spacer(1, 3))
    s.append(encadre([
        Paragraph("<b>Mot de passe d'accès :</b> &nbsp;<font name='FB' size='13'>ADMINPROF</font>", corps),
        Spacer(1, 4),
        Paragraph(
            "<i>Attention</i> - ce mot de passe est volontairement distribué uniquement via ce guide (et non "
            "affiché sur la page de téléchargement du site) pour éviter qu'un élève ne le retrouve en tapant "
            "« Biathlon VMA mot de passe » dans un moteur de recherche. Ne le communiquez pas aux élèves : il "
            "ne protège pas des données sensibles, mais évite que le barème soit modifié par mégarde ou par "
            "curiosité pendant une séance.", note),
        Spacer(1, 4),
        Paragraph(
            "Depuis la section « Configuration des barèmes », vous pouvez définir un mot de passe qui vous est "
            "propre (bouton « Enregistrer ce mot de passe ») pour renforcer la protection : une fois "
            "personnalisé, <b>ADMINPROF ne fonctionne plus directement</b> - sinon un élève qui connaîtrait "
            "seulement ADMINPROF pourrait contourner votre mot de passe. En cas d'oubli, 3 tentatives incorrectes "
            "sur l'écran de connexion font apparaître un bouton pour réinitialiser au mot de passe par défaut "
            "(vous pourrez ensuite en définir un nouveau).", note),
    ]))

    s.append(Spacer(1, 8))
    s.append(P("Biathlon VMA - application développée par <b>Nathalie Prenois</b>, professeure EPS (Antibes), "
               "<b>https://outils-eps.fr</b>",
               ParagraphStyle('fin', parent=note, alignment=1, textColor=GRIS)))
    return s


doc = BaseDocTemplate(SORTIE, pagesize=A4, leftMargin=20 * mm, rightMargin=20 * mm, topMargin=15 * mm,
                      bottomMargin=15 * mm, title="Guide professeur - Biathlon VMA",
                      author='Nathalie Prenois', subject='Biathlon VMA version %s' % VERSION)
cadre = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id='f')
doc.addPageTemplates([PageTemplate(id='p', frames=[cadre], onPage=en_tete)])
doc.build(contenu())
print('OK', SORTIE, 'version', VERSION)
