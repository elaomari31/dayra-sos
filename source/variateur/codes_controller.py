"""Elevator controllers (armoires de commande). Lines: code|nom|family|note (note optional).
817 = lower slowdown switch, 818 = upper one; ML1/ML2 = floor magnets; 120/125/130/135/140 = safety chain taps."""
S = []
def add(brand, series, title, url, src, text, **k):
    S.append(dict(brand=brand, series=series, doc=title, url=url, src=src, text=text, lift=True, kind="armoire", **k))

add("Hedefsan", "HD200XS", "HD200XS User Manual", "https://hedefsan.net/upload/teknik/62462136_HD200XSUserManual.pdf", "hd200", """
01|STOP interrompu|CHAIN
02|Contact de porte (fiche) interrompu|DLOCK
03|Serrure interrompue|DLOCK
04|Retour contacteurs|CON
05|PTC moteur|MOT
06|Erreur de compteur d'étage|MAG
07|Distance / passage d'étage|TRAVEL
08|Serrure non fermée|DCLOSE
09|Contact de porte (fiche) non fermé|DCLOSE
10|Aucune limite basse / haute|LIMSW
11|Phase R absente|PHNET
12|Phase S absente|PHNET
13|Phase T absente|PHNET
14|Phases absentes|PHNET
15|Tension basse|V24
16|Mouvement involontaire|UCM|Après réparation de la cause : appuyer 60 secondes sur EXIT pour effacer le défaut.
17|Frein moteur|MBR|Après réparation de la cause : appuyer 60 secondes sur EXIT pour effacer le défaut.
18|Mouvement en sens inverse|CMD|Après réparation de la cause : appuyer 60 secondes sur EXIT pour effacer le défaut.
19|Mettre en position correcte (817 / 818)|LIMSW
20|Pas d'impulsions codeur|ENC
21|Court-circuit ML|MAG|Après réparation de la cause : appuyer 60 secondes sur EXIT pour effacer le défaut.
""")

add("Hedefsan", "HD-BE (erreurs permanentes)", "HD-BE User Guide", "https://hedefsan.net/assets/dokumanlar/HD-BE-User-Guide-EN.pdf", "HD-BE-User-Guide-EN.pdf", """
1|Mouvement involontaire (Inverse movement)|UCM|Réparer d'abord la cause, puis maintenir ESC jusqu'à ce que le défaut disparaisse.
2|Mouvement en sens inverse|CMD|Réparer d'abord la cause, puis maintenir ESC jusqu'à ce que le défaut disparaisse.
3|Court-circuit ML|MAG|Réparer d'abord la cause, puis maintenir ESC jusqu'à ce que le défaut disparaisse.
4|Pontage (Bridging error)|BRIDGE|Réparer d'abord la cause, puis maintenir ESC jusqu'à ce que le défaut disparaisse.
5|Contact du limiteur de vitesse (Reg. switch)|GOV|Réparer d'abord la cause, puis maintenir ESC jusqu'à ce que le défaut disparaisse.
6|Court-circuit serrure|BRIDGE|Réparer d'abord la cause, puis maintenir ESC jusqu'à ce que le défaut disparaisse.
7|Surveillance du frein moteur|MBR|Réparer d'abord la cause, puis maintenir ESC jusqu'à ce que le défaut disparaisse.
8|Survitesse|OS|Réparer d'abord la cause, puis maintenir ESC jusqu'à ce que le défaut disparaisse.
9|Retour contacteurs KRC|CON|Réparer d'abord la cause, puis maintenir ESC jusqu'à ce que le défaut disparaisse.
""", partial=True)

# The manual is a scan without text: read by eye from pages 19-22 of the printed numbering.
add("Konel", "Revo-LC", "Revo-LC 81/20 Asansör Kumanda Kartı Kullanım Kılavuzu (2019)", "https://www.mrlift.com.tr/1567066761.pdf", None, """
01|Communication cabine (CAN1)|LCOM|Vérifier que GND passe de chaque côté de CANH et CANL dans le câble pendentif.
02|Communication paliers (CAN2)|LCOM|Vérifier la présence de la résistance de fin de ligne.
03|Porte ne se ferme pas|DCLOSE|Réglage B05 (attente de la serrure). Contrôler les relais de fermeture A3-B3 de la carte cabine.
04|Porte ne s'ouvre pas|DOPEN|Contrôler les relais d'ouverture A5-B5 de la carte cabine.
05|Hors zone de travail|MAG|Contrôler le signal du codeur et la position des aimants d'étage.
06|Temps grande vitesse dépassé|TRAVEL|Réglage B06.
07|ML1/ML2 absent à l'approche|MAG|Revoir les courbes de ralentissement I02, I03 et I04, puis refaire l'apprentissage de la gaine.
08|Erreur de comptage codeur|ENC
09|Ouverture de porte hors zone|MAG
10|Fermeture de porte hors zone|MAG
11|120 coupé en marche|CHAIN
12|125 coupé en marche|DLOCK
13|130 coupé en marche|DLOCK
14|120 coupé à l'arrêt|CHAIN
15|KRC 1 : retour contacteur présent en marche|CON
16|KRC 2 : retour contacteur absent à l'arrêt|CON
17|UCM : mouvement en zone de porte|UCM
18|Contact UCM, machine sans réducteur|MBR|La carte surveille le microcontact du frein.
19|Contact UCM, machine à réducteur|GOV|La carte surveille le contact de la bobine du limiteur de vitesse.
20|Sécurité porte cabine et palière absente|DCLOSE|Si la porte n'a pas de fin de course, voir C06.
21|Pontage de porte : porte non ouverte|BRIDGE
22|Pontage de porte détecté|BRIDGE
23|Limite haute 818 coupée|LIMSW
24|Limite basse 817 coupée|LIMSW
25|Défaut variateur (entrée DFI)|VFDF
26|PTC moteur|MOT
27|Dépassement de temps programme|PAR|Revoir les temporisations.
28|Secours UPS non terminé|RESC|Réglage H03.
29|817 et 818 coupés ensemble|LIMSW
30|Mise à niveau non terminée|TRAVEL|Réglage B32.
31|ML1/ML2 absent en zone de porte|MAG|Revoir les courbes de ralentissement I02, I03 et I04.
32|Surcharge cabine (entrée 804)|OVLOAD
33|Charge maximale|OVLOAD
34|Destination perdue|CPU|Le manuel demande de contacter le fournisseur.
35|ML1/ML2 absent au départ|MAG
36|Compteur M0|MAG
37|Communication duplex (CAN3)|LCOM
38|Pas de mouvement|TRAVEL|Contrôler les sorties de vitesse et de sens et les réglages du variateur.
39|Alimentation 24V sous 19V|V24
40|Temps petite vitesse dépassé|TRAVEL|Réglage B07.
41|Ordre des phases RST|PHSEQ
42|Phase RST manquante|PHNET
43|135 coupé en marche|DLOCK
44|140 coupé en marche|DLOCK
49|Étage non trouvé en montée|MAG|Contrôler aussi 817 et 818.
""", seen="image")

add("Arkel", "ARCODE", "Arcode Hızlı Kurulum Kılavuzu V2.13 (TR)", "https://orpanelektrik.com.tr/tema/genel/uploads/urunler/katalog/Arcode-H%C4%B1zl%C4%B1-Kurulum-K%C4%B1lavuzu.V213.tr.pdf", "arcode", """
01|Lecture des paramètres impossible|MEM
02|Écriture des paramètres impossible|MEM
03|Paramètres plus récents que le logiciel|PAR
04|Communication carte ENCA|ENC|Contrôler la nappe entre ENCA et Arcode, la LED de la carte et le type de codeur.
05|Configuration DIP switch|CPU|Le manuel demande de contacter ARKEL.
06|Canal codeur non connecté|ENC
07|Courant au-dessus de la limite du variateur|OC
08|Courant longtemps proche de la limite du variateur|OLI|Vérifier l'équilibrage et l'ouverture du frein.
10|Contacteurs principaux : chute non détectée|CON|L'entrée KRC doit être active quand les contacteurs retombent.
11|Contacteurs principaux : collage non détecté|CON|Si 140 arrive sans 140P, contrôler la carte de pontage de porte.
12|Frein : fermeture non détectée|MBR|Le signal 100 doit arriver sur BRC quand le frein est fermé.
13|Frein : ouverture non détectée|MBR
14|Surtension bus DC|OV|La tension réseau ne doit pas dépasser 420 V. Contrôler la résistance de freinage.
15|Sous-tension bus DC|UV|La tension réseau ne doit pas descendre sous 340 V.
16|Défaut module de puissance (IPM)|SC|En inspection : arrêter en appuyant sur les deux boutons ensemble. En service normal, contrôler la résistance de freinage et la chaîne de sécurité.
17|Mesure de vitesse codeur incohérente|ENC
18|Survitesse cabine|OS
19|Vitesse de référence non atteinte|DEV
20|Communication avec le codeur impossible|ENC
21|Phase réseau absente|PHNET
22|Ordre des phases incorrect|PHSEQ
23|Alimentation 24V faible|V24|Moins de 20 VDC.
24|Cabine au-dessus du dernier étage|MAG
25|Cabine sous le premier étage|MAG
26|Somme des courants non nulle|GF
27|Temps de course maximal dépassé|TRAVEL
28|Signal EN absent|CON|Le signal 100 doit arriver sur EN quand les contacteurs ferment. Revoir le réglage de la carte de pontage de porte.
29|Court-circuit ML1-ML2|MAG|Défaut permanent.
30|Ordre ML1-ML2 incorrect ou illisible|MAG|ML1 en bas et ML2 en haut. Défaut permanent.
31|Porte(s) non fermée(s)|DCLOSE
32|Porte(s) non ouverte(s)|DOPEN
33|Porte(s) non verrouillée(s)|DCLOSE|Contrôler 137 et 140.
34|140 présent sans 130|BRIDGE|Contrôler le raccordement de la chaîne de sécurité.
35|Chaîne de sécurité (120) coupée en marche|CHAIN
36|Codeur absolu (Elgo LIMAX)|ENC|Voir l'écran « Limax Durumu » dans le menu Info.
37|140 coupé en marche|DLOCK
38|Position codeur différente des aimants|ENC|Écart supérieur à 15 cm : aimant déplacé, ou glissement des câbles ou de l'accouplement du codeur.
39|Aimant d'étage non vu|MAG
40|Signal séisme|EMERG|Défaut permanent.
41|817 n'a pas été coupé|LIMSW|Défaut permanent.
42|817 n'est pas revenu|LIMSW
43|818 n'a pas été coupé|LIMSW|Défaut permanent.
44|818 n'est pas revenu|LIMSW
45|Fin de course de porte|DCLOSE|Revoir P0013 et P0020.
47|Résistance de freinage trop chaude|BRK|Vérifier la valeur de la résistance et sa ventilation.
48|Radiateur trop chaud|OH|Réglage P0774.
49|Défaut externe XER1 (arrêt immédiat)|EXT
50|Défaut externe XER2 (arrêt à l'étage)|EXT
51|Blocage externe XBL1 (arrêt immédiat)|EXT
52|Blocage externe XBL2 (arrêt à l'étage)|EXT
53|Sens codeur inversé|ENC|Changer le sens du codeur dans le menu ; avec un moteur sans réducteur, refaire l'auto-réglage.
54|Erreur OGD (maintien au départ)|PAR|Réduire le gain de maintien au démarrage.
55|Contacteur tombé|CON
56|817 et 818 coupés ensemble|LIMSW
57|Courant moteur déséquilibré|OPH
58|Offset des capteurs de courant|INT
59|Cabine en sens inverse|LIMSW|Vérifier aussi le sens du moteur en inspection.
60|Pontage de portes (carte DBR)|BRIDGE
61|Erreur CPU (UDI)|CPU
62|Erreur CPU (Overflow)|CPU
63|Erreur CPU (Watchdog)|CPU
65|Communication carte DFC|BRIDGE|P1029. Contrôler le raccordement de la carte et sa version.
66|Contacts de porte ou carte DFC|BRIDGE
71|Clé de licence (dongle) absente|PAR|P0839.
72|Fonction limitée par la licence|PAR|P0839.
73|Accès gaine détecté|PIT|Défaut permanent.
74|Angle d'offset codeur introuvable|ENC|Type de codeur probablement erroné.
75|Retour verrou cabine (CML)|GOV|Défaut permanent.
76|Clé de réarmement gaine active|PIT
79|Courant au-dessus de la limite moteur|OC
80|Courant longtemps proche de la limite moteur|OLM|P0159 et P0429.
81|Identité de groupe en double|LCOM|P0086.
82|Nombre d'étages différent dans le groupe|PAR|P0002.
83|Verrou APRE non ouvert|GOV|P0788. Défaut permanent.
84|Verrou APRE non fermé|GOV|P0788 et P0804. Défaut permanent.
85|Référence codeur|ENC|P0868. La roue du codeur glisse peut-être.
86|UCM détecté|UCM|Défaut permanent.
87|Sortie de la zone de mise à niveau|UCM|P0075. Défaut permanent.
88|Survitesse pendant la mise à niveau|OS|P0814.
89|Cabine non tenue au départ|DEV|Régler KP et KD pour le maintien au démarrage.
90|Survitesse pendant la pré-ouverture|OS|P0813.
91|Gaine trop longue (apprentissage)|WELL
92|Suivi de position|ENC|P1085.
93|Date d'entretien dépassée|SRV|P1005 et P1006.
94|Fusible éclairage cabine|EXT|Pas de 220 V sur la carte cabine IBC-S.
95|Clé de dégagement manuel (MEM / SEV)|INFO|La commande de secours manuelle est active alors que le courant est présent : la remettre en position normale.
96|Test UPS échoué|RESC|Défaut permanent.
97|Limite d'inversions de sens atteinte|ROPE|P0964. Défaut permanent.
98|Périphérique critique hors service|LCOM
99|Correction du glissement des câbles|ROPE|La remise à niveau a dépassé 100 cm : contrôler le glissement des câbles sur la poulie.
""")

add("Arkel", "ARL-300", "ARL-300 User Manual V25 (TR/EN)", "https://www.cenkahomelift.com/FileUpload/ep903110/File/arl-300_user_manual_v25_turkce-eng.pdf", "arl300", """
H1|Porte non verrouillée, 140 absent|DCLOSE
H2|Temps maximal entre étages dépassé|TRAVEL
H3|Porte non fermée depuis longtemps|DCLOSE
H4|Temps maximal en petite vitesse dépassé|TRAVEL
H5|Limites haute et basse ouvertes ensemble|LIMSW
H6|Limite haute coupée en descente|LIMSW
H7|Limite basse coupée en montée|LIMSW
H8|PTC moteur ouvert|MOT
H9|Erreur système|CPU
H10|Retour contacteurs|CON
H11|Court-circuit ML1 / ML2|MAG
H12|Relais de pontage SR2 et SR3 ne collent pas|BRIDGE
H13|Relais de pontage SR2 ou SR3 ne retombent pas|BRIDGE
H14|Retour du relais de pontage SR1|BRIDGE
H15|Défaut réseau RST|PHNET
H16|Alimentation 24V (100) trop basse|V24
H17|PTC ouvert, moteur trop chaud|MOT
H18|Défaut reçu du variateur VVVF|VFDF
H19|Même identité de groupe|LCOM
H20|120 (STOP) absent|CHAIN
H21|Retour du relais de sécurité externe|CON
H22|Date d'entretien dépassée|SRV
H23|Test de la vanne A3 (HDU)|HYD
H24|Détection UCM|UCM
H25|Retour contacteurs|CON
H26|Retour du frein|MBR
H27|Retour du frein|MBR
H28|Circuit de sécurité des portes ponté|BRIDGE
H29|Erreur i-Valve|HYD
H30|Ordre ML1 / ML2 inversé|MAG
H31|Nombre de zones de porte incorrect|MAG
H32|817 / 818 activé dans le mauvais sens|LIMSW
H33|Sens codeur inversé|ENC
H34|Pas de signal codeur|ENC
""")

add("Aybey", "ALC", "ALC kumanda kartı hata listesi (TR)", "https://aybey.com/app/uploads/2021/07/ALC-kumanda-karti-hata-listesi.pdf", "alc", """
1|STOP (120) coupé|CHAIN
2|125-130 coupé en marche|DLOCK
3|140 coupé en marche|DLOCK
6|Temps entre étages dépassé|TRAVEL|En petite vitesse : C09.
7|Porte ne s'ouvre pas|DOPEN|C04 pour la porte A, C34 pour la porte B.
8|Porte ne se ferme pas|DCLOSE|C03 pour la porte A, C33 pour la porte B.
9|817 et 818 absents|LIMSW
11|Erreur de compteur|MAG|Le numéro d'étage ne correspond pas à 817 / 818.
12|Sens codeur incorrect|ENC|Inverser ENA et ENB.
13|Pas de signal codeur|ENC|C29.
14|Erreur bypass|BRIDGE|L'entrée BTP est active en mode normal : remettre la clé de bypass en place.
15|Étage de parking incorrect|PAR|B04 ne doit pas dépasser A01-1.
16|Étage incendie incorrect|PAR|B05 ne doit pas dépasser A01-1.
18|Cabine ne répond pas|LCOM|A18. Observer les LED BE et LE.
19|Communication paliers|LCOM|A19. Observer les LED BE et LE.
20|PTC / thermistance absent|MOT
21|HU-HD absents|LIMSW|A11. Contacts de grande vitesse HU et HD.
22|Température moteur de porte|EXT|Entrée DTP.
23|Réinitialisation désactivée|INFO|B30.
24|Gaine non apprise|WELL
25|Données codeur incorrectes|WELL
26|Température local machine|MROOM|B43 est la limite haute.
27|Défaut variateur|VFDF|Entrée DER.
29|Contacteur collé|CON|Entrée CNT.
30|Modem GSM|COM
31|Ordre des phases|PHSEQ
32|Relais de phase externe (FKI)|PHNET
33|ML2 ouvert à l'étage|MAG
34|Court-circuit ML2|MAG
35|Phase L1/R absente|PHNET
36|Phase L2/S absente|PHNET
37|Phase L3/T absente|PHNET
39|Numéro de groupe|LCOM|A13.
40|Contacts de porte ouverts, porte fermée|DCLOSE|KL1 et KL2.
41|Temps de mise à niveau dépassé|TRAVEL|C16.
44|KL1 - KL2 absents en bypass|DCLOSE
45|Pontage carte SDB|BRIDGE
49|Secours : porte non ouverte|DOPEN
50|Secours : porte non fermée|DCLOSE
52|Secours : temps maximal dépassé|RESC|C41.
53|ML1 ouvert à l'étage|MAG
54|Court-circuit ML1|MAG
55|Piston : stop haut (hydraulique)|LIMSW|Défaut permanent, à effacer à la main après contrôle.
56|Réarmement incendie|EMERG|B46.
57|Bouton palier bloqué|BTN|B16.
58|Alerte séisme|EMERG|DPM.
59|Autorisation de marche absente 1 (GMV NGV-A3)|HYD|RDY et RUN ouverts ensemble.
60|Autorisation de marche absente 2 (GMV NGV-A3)|HYD|RDY et RUN fermés ensemble.
61|Signal NGV au départ|HYD
62|Signal NGV à l'arrêt|HYD
63|UCM externe|UCM
64|Frein resté ouvert|MBR|BR1 et BR2.
65|Frein non ouvert|MBR|BR1 et BR2.
66|SGC erreur 1|GOV
67|SGC erreur 2|GOV
68|Vanne de sécurité|HYD
69|Vanne de descente|HYD
70|Contact limiteur erreur 3|GOV|SGO.
72|UCM|UCM
73|Contact limiteur erreur 1|GOV|SGO et bobine A3.
74|Contact limiteur erreur 2|GOV|SGO et bobine A3.
75|Erreur i-Valve|HYD|RDY.
76|Interrupteurs d'étage extrême 917 / 918|LIMSW
77|HD / HU|LIMSW
78|Communication codeur CAN|ENC|A05.
79|Apprentissage codeur|WELL
82|Court-circuit CNT|CON
84|Carte ALSK / ALPK absente|LCOM
85|SDB 141|BRIDGE
87|Réarmement inspection cuvette|PIT|Tourner une fois la clé KRR, portes fermées.
88|Court-circuit KL1|BRIDGE
89|Court-circuit KL2|BRIDGE
90|Port CAN du groupe|PAR|A18, A19 et A20.
91|Temps came mobile (lirpomp)|DCLOSE
92|Communication fond de cuvette (SPB)|LCOM|A19 et A23.
""")

add("Aybey", "Série AC (ACT)", "ACT Kumanda Kartı Hata Listesi (TR)", "https://aybey.com/app/uploads/2021/07/ACT-Kumanda-Karti-Hata-Listesi.pdf", "act", """
1|STOP coupé|CHAIN
2|Contact de porte (130) coupé en marche|DLOCK
3|Serrure (140) coupée en marche|DLOCK
4|Limite basse 817 coupée|LIMSW
5|Limite haute 818 coupée|LIMSW
6|Temps entre étages dépassé|TRAVEL|C08 et C09.
7|Porte ne s'ouvre pas|DOPEN|C04.
8|Temps maximal de verrouillage|DCLOSE|C05.
9|817 et 818 ouverts ensemble|LIMSW
10|Information d'étage incorrecte|MAG
11|Erreur de compteur|MAG
12|Sens codeur incorrect|ENC|Inverser ENA et ENB.
13|Pas de signal codeur|ENC
15|Étage de parking incorrect|PAR|A01.
16|Étage incendie incorrect|PAR
17|Système de trafic : carte PI absente|PAR
18|Communication cabine|LCOM
19|Communication paliers|LCOM
20|PTC / thermistance absent|MOT
21|Limites hautes vitesses ouvertes (HU, HD)|LIMSW|A11.
25|Données codeur incorrectes|WELL
26|Température local machine|MROOM|THR.
27|Défaut variateur ou groupe hydraulique|VFDF
28|Erreur de mise à niveau|MAG|MKU et MKD.
29|Contacteur collé|CON|CNT.
30|Phase manquante|PHNET
31|Ordre des phases|PHSEQ
32|Relais de phase externe|PHNET
33|ML2 ouvert à l'étage|MAG
34|Court-circuit ML2|MAG
35|Phase L1/R absente|PHNET
36|Phase L2/S absente|PHNET
37|Phase L3/T absente|PHNET
38|Pas de mouvement|TRAVEL|C21. Mettre 0 si RUN n'est pas utilisé.
39|Numéro de groupe en double|LCOM|A13.
40|Carte EMD sans communication|RESC
41|Temps de mise à niveau dépassé|TRAVEL|C23.
42|CAN-0 : erreur de ligne|LCOM
43|CAN-0 : erreur de bus|LCOM
44|Temps moteur maximal dépassé|TRAVEL|C28.
45|Pontage carte SLB|BRIDGE
46|Secours : onduleur transformateur absent|RESC
47|Secours : onduleur moteur absent|RESC
48|Secours : batterie faible|RESC
49|Secours : porte non ouverte|DOPEN
50|Secours : porte non fermée|DCLOSE
51|Secours : courant moteur trop élevé|RESC|B30.
52|Secours : temps maximal dépassé|RESC|C25.
53|ML1 ouvert à l'étage|MAG
54|Court-circuit ML1|MAG
55|Hydraulique : stop haut|LIMSW
56|Pas de 24V signal|V24
57|Bouton bloqué|BTN
58|Alerte séisme|EMERG|DPM.
59|Autorisation de marche absente (RDY et RUN passifs)|HYD
60|Autorisation de marche absente (RDY et RUN actifs)|HYD
61|Signal NGV au départ|HYD
62|Signal NGV à l'arrêt|HYD
63|UCM externe|UCM
64|Frein resté ouvert|MBR|BR1 et BR2.
65|Frein non ouvert|MBR|BR1 et BR2.
66|Contact KSG (SGC non passif)|GOV
67|Contact KSG (SGC actif)|GOV
68|Vanne supplémentaire|HYD
69|Vanne de descente|HYD
70|Contact du limiteur|GOV
71|Zone non définie|WELL
72|UCM|UCM
73|Contact SGO non actif|GOV
74|Contact SGO non passif|GOV
75|Erreur iValve|HYD|RDY.
76|Interrupteurs d'étage extrême 917 / 918|LIMSW|B61.
77|HD / HU|LIMSW
78|Communication codeur CAN|ENC
79|Apprentissage codeur|WELL
""")

# Codes as printed in chapter 7 of the manual: H1. ... H9., H19., H.22 ... H.26, then text messages.
add("EEM", "Gizmo+A3", "GIZMO+A3 Asansör Kumanda Kartı 2.30 (TR)", "https://www.eem.com.tr/upload/pdftr_GIZMOA3.ASANSOR.KUMANDA.KARTI_1506668100.pdf", "gizmo", """
H1|STOP ouvert (Stop Hatasi)|CHAIN
H2|Porte ouverte (KapiAcik)|DCLOSE
H3|PTC moteur|MOT
H4|Retour contacteurs KRC|CON
H5|Surcharge cabine (AsiriYuk)|OVLOAD|Entrée 804.
H6|818 limite haute absente|LIMSW
H7|817 limite basse absente|LIMSW
H8|Temps petite vitesse dépassé|TRAVEL
H9|Temps grande vitesse dépassé|TRAVEL
H19|Tension basse (DusukVoltaj)|V24|Alimentation de la carte inférieure à 17 V.
H.22|Défaut variateur (SURUCU HATA)|VFDF|Entrée ST.
H.24|Séisme (Deprem)|EMERG|Entrée 815.
H.25|Incendie (Yangin)|EMERG
H.26|UCM|UCM|Réglage 51. Après réparation de la cause : ESC pendant 5 secondes.
Uygun Konuma Al|Mettre en position correcte (817 et 818 coupés)|LIMSW
TersYondeHareket|Mouvement en sens inverse|MAG|Inverser ML1 et ML2, puis ESC pendant 5 secondes.
istemDisiHareket|Mouvement involontaire|UCM|Après réparation de la cause : ESC pendant 5 secondes.
M.Freni Hatasi|Frein moteur|MBR|Réglage 43 et entrée BRK. Après réparation de la cause : ESC pendant 5 secondes.
Sinyal Kisa Devre|Court-circuit signaux d'afficheur|V24|Court-circuit dans les fils des afficheurs d'étage ou de cabine.
ML KisaDevre|Court-circuit ML1 / ML2|MAG
[R] Faz Hatasi|Phase R absente|PHNET
[S] Faz Hatasi|Phase S absente|PHNET
[T] Faz Hatasi|Phase T absente|PHNET
Enkoder Hatasi|Défaut codeur|ENC
Reg.Bob.Birakmadi|Bobine du limiteur restée collée|GOV|Après réparation de la cause : ESC pendant 5 secondes.
""")

add("STEP", "F5021B", "Manual F5021B (EN)", "https://www.mrlift.com.tr/stepf5021b.pdf", "mr_stepf5021b", """
01|Échéance d'entretien dépassée|SRV
02|Chaîne de sécurité ouverte|CHAIN
03|Fin de course haut atteint|LIMSW
04|Fin de course bas atteint|LIMSW
05|Porte ne s'ouvre pas (8 essais)|DOPEN
06|Porte ne se ferme pas (8 essais)|DCLOSE
07|Contact de serrure palière ponté|BRIDGE|La serrure reste fermée 3 secondes après l'ouverture de la porte.
08|Communication cabine (CAN)|LCOM
09|Défaut variateur (entrée X9)|VFDF
10|Interrupteur de ralentissement haut|LIMSW
11|Interrupteur de ralentissement bas|LIMSW
13|Interrupteur d'extrémité|LIMSW
15|Étage extrême incohérent|LIMSW
16|Ralentissement haut trop court|LIMSW|Augmenter la distance selon la vitesse nominale.
17|Ralentissement bas trop court|LIMSW|Augmenter la distance selon la vitesse nominale.
18|Entrée de surveillance de porte (X24)|DLOCK
19|Fins de course porte actifs ensemble|DCLOSE
20|Étage principal ou de service mal réglé|PAR
21|Moteur trop chaud (PTC)|MOT
22|Cabine en sens inverse|ENC
23|Survitesse|OS
24|Sous-vitesse|DEV
25|Temps de marche dépassé|TRAVEL|F62.
27|Capteur de mise à niveau montée|MAG
28|Capteur de mise à niveau descente|MAG
29|Température local machine (X21)|MROOM
30|Éclairage cabine absent|EXT
31|Glissement : mouvement à l'arrêt|UCM|Le codeur voit un mouvement alors que l'ascenseur est arrêté : contrôler le frein et les câbles.
32|Sécurité coupée en marche|CHAIN|Une serrure de porte peut en être la cause.
33|Serrure de porte pontée|BRIDGE
34|Contacteur moteur 1 (K1)|CON|Y2 et X15.
35|Contacteur de frein (K8)|MBR|Y0 et X17.
36|Contacteur moteur 2 (K2)|CON|Y3 et X16.
37|Relais de serrure|BRIDGE
38|Contact de frein|MBR|X22 et X23.
39|Relais de chaîne de sécurité|CON
40|Signal de marche variateur|CMD
45|Relais de mise à niveau porte ouverte|BRIDGE
54|Serrures palière et cabine différentes|DLOCK
58|Ralentissement descente mal monté (1)|LIMSW
59|Ralentissement descente mal monté (2)|LIMSW
60|Ralentissement descente mal monté (3)|LIMSW
61|Ralentissement descente mal monté (4)|LIMSW
62|Ralentissement montée mal monté (1)|LIMSW
63|Ralentissement montée mal monté (2)|LIMSW
64|Ralentissement montée mal monté (3)|LIMSW
65|Ralentissement montée mal monté (4)|LIMSW
66|Nombre d'interrupteurs de ralentissement|PAR
67|Capteurs de niveau inversés|MAG
68|Longueur de zone de niveau|MAG
69|Nombre d'étages en apprentissage|WELL
70|Apprentissage impossible|WELL
""")
