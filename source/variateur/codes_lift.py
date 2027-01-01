"""Drives made for elevators. Lines: code|nom|family|note (note optional)."""
S = []
def add(brand, series, title, url, src, text, **k):
    S.append(dict(brand=brand, series=series, doc=title, url=url, src=src, text=text, lift=True, **k))

add("Yaskawa", "L1000V", "L1000V Quick Start Guide TOWP C710606 50B (TR)", "https://www.yaskawa.de/_downloads/download_d5260", "f11", """
bb|Blocage de sortie (Base Block)|INFO|Une entrée logique a coupé la sortie du variateur. Vérifier les fonctions des entrées et la séquence de l'armoire.
CF|Défaut de contrôle|LIM|Limite de couple atteinte trop longtemps pendant la décélération. Revoir la charge, L7-01 à L7-04 et les données du moteur.
CPF02|Défaut circuit de commande (CPF02 à CPF24)|INT
CrST|Réarmement impossible|CMD|Réarmement demandé alors que l'ordre de montée ou de descente est encore présent. Retirer l'ordre, puis réarmer.
dEv|Écart de vitesse|DEV|Réglages F1-10 et F1-11.
EF|Erreur commande montée/descente|CMD|Ordres de montée et de descente présents ensemble pendant plus de 500 ms.
EF03|Défaut externe (EF03 à EF07, entrées S3 à S7)|EXT
FrL|Référence de vitesse absente|CMD|L'ordre de montée ou de descente est arrivé avant la sélection de vitesse.
GF|Défaut de terre|GF|Le courant de fuite a dépassé 50 % du courant nominal.
Hbb|Safe Disable ouvert|STO|L'entrée H1-HC est ouverte. Vérifier la chaîne de sécurité.
HbbF|Safe Disable : un seul canal|STO
LF|Perte de phase de sortie|OPH
oC|Surintensité|OC|Peut aussi apparaître si le contacteur moteur s'ouvre en marche.
oH|Surchauffe radiateur (alarme)|OH
oH1|Surchauffe radiateur|OH
oL1|Surcharge moteur|OLM
oL2|Surcharge variateur|OLI
ov|Surtension DC|OV
oS|Survitesse|OS|Réglages F1-08, F1-09 et C5.
PF|Perte de phase d'entrée|IPH
PGo|Codeur déconnecté|ENC|Vérifier aussi que le frein s'ouvre avant l'accélération (F1-14).
rr|Transistor de freinage|BRK
SE1|Retour contacteur moteur|CON|Le signal du contacteur n'est pas arrivé dans le temps S1-10.
SE2|Courant de démarrage insuffisant|CON|Courant au démarrage inférieur à 25 % du courant à vide.
SE3|Courant de sortie insuffisant|CON|Courant en marche inférieur à 25 % du courant à vide.
SE4|Retour frein|MBR
Uv1|Sous-tension DC|UV|Le seuil se règle dans L2-05.
Uv2|Sous-tension alimentation de commande|PSU
Uv3|Circuit de précharge|CHG
oPE01|Capacité variateur incorrecte|PAR|Corriger o2-04.
oPE02|Paramètre hors plage|PAR
oPE03|Entrées multifonctions incompatibles|PAR|Revoir H1-03 à H1-08.
oPE08|Fonction incompatible avec le mode de contrôle|PAR
oPE10|Courbe V/f incorrecte|PAR
Er-01|Auto-réglage : données moteur|TUN
Er-02|Auto-réglage : câblage|TUN
Er-03|Auto-réglage interrompu (STOP)|TUN
Er-04|Auto-réglage : résistance|TUN
Er-05|Auto-réglage : courant à vide|TUN
Er-08|Auto-réglage : glissement|TUN
Er-09|Auto-réglage : accélération|TUN|Augmenter C1-01 et vérifier L7-01 et L7-02.
Er-11|Auto-réglage : vitesse moteur|TUN
Er-12|Auto-réglage : détection courant|TUN|Vérifier que le contacteur moteur est fermé pendant l'opération.
End1|Alerte réglage V/f|TUN
End2|Alerte saturation noyau|TUN
End3|Alerte courant nominal|TUN
End4|Erreur calcul glissement|TUN
End5|Erreur résistance|TUN
End6|Alerte inductance de fuite|TUN
End7|Alerte courant à vide|TUN
""")
add("Yaskawa", "L1000A", "L1000A Technical Manual Addendum TOEPC710616134G", "https://www.yaskawa.eu.com/_downloads/download_d18929", "f10", """
dEv|Écart de vitesse|DEV|Réglages F1-10 et F1-11. Vérifier l'ouverture du frein.
dv3|Détection d'inversion|ENC|Revoir E5-11, F1-05 et l'ordre des phases du moteur.
TCF|TDCC : durée de vie câbles atteinte|ROPE
TCE|TDCC : erreur EEPROM|MEM
TCA|TDCC : alarme câbles|ROPE|Les câbles sont à remplacer prochainement.
TCS|TDCC : à configurer|PAR
""", partial=True)
add("KEB", "COMBIVERT F5 Elevator", "F5 Elevator Reference Manual v3.34", "https://www.kebamerica.com/wp-content/uploads/2023/08/00F5LUB-K334-Combivert-F5-Reference-v3.34.pdf", "kebf5", """
EOP|Error Over Voltage (1)|OV|Seuil : 840 VDC pour un variateur 460 V, 400 VDC pour un 230 V. Contrôler la résistance et le transistor de freinage.
EUP|Error Under Voltage (2)|UV|Seuil : 240 VDC pour un variateur 460 V, 216 VDC pour un 230 V.
EOC|Error Over Current (4)|OC|S'il apparaît à chaque démarrage : défaut de terre, contacteur moteur usé ou transistor en court-circuit.
EOHI|Surchauffe interne (6)|OH
EnOHI|Surchauffe interne terminée (7)|INFO
EOH|Surchauffe module de puissance (8)|OH
EOL|Surcharge (16)|OLI|Vérifier l'ouverture du frein et les données du moteur et du codeur.
EnOH|Surchauffe module terminée (36)|INFO
EdOH|Error Motor Overheat (9)|MOT|Sonde raccordée sur T1 et T2.
nEdOH|Moteur refroidi, réarmement possible (11)|INFO
EPU|Error Power Unit (12)|INT|Contrôle et réparation par le fabricant.
no_PU|Power Unit Not Ready (13)|INT|Vérifier la nappe entre la carte de commande et la puissance.
ELSF|Error Charge Relay (15)|CHG
nEOL|Surcharge terminée (17)|INFO|Le réarmement est maintenant possible.
EBus|Error HSP5 Serial Com. (18)|KEY|Vérifier la console et le connecteur X6C.
EOL2|Surcharge basse vitesse (19)|OLI|Revoir les données du moteur et du codeur LE02, LE03 et LE06.
nEOL2|Surcharge basse vitesse terminée (20)|INFO
EOH2|Protection électronique moteur (30)|OLM|Revoir LM08, LM09 et LM11.
EEF|Défaut externe (31)|EXT
EEnC1|Error Encoder 1 (32)|ENC
EENCC|Error Encoder Interface (35)|ENC|Voir LE12 pour le détail.
EPuci|Unité de puissance invalide (49)|INT
EPuch|Unité de puissance changée (50)|INFO|Disparaît automatiquement.
EHyb|Carte codeur invalide (52)|ENC|Vérifier la carte codeur et ses broches.
Ebr|Courant moteur faible (56)|CON|Contrôler le contacteur moteur, les fils et les enroulements du moteur.
EInI|Initialisation MFC (57)|INT|Remplacer la carte de commande.
EOS|Survitesse (58)|OS|Seuil 110 %. Revoir LN01 à LN03.
EHybC|Carte codeur changée (59)|INFO|Si elle ne disparaît pas, ressaisir LE01.
ECdd|Calcul données moteur (60)|TUN|Revoir LM01 à LM07 et la fermeture du contacteur moteur.
bbL|Base Block (76)|INFO|La validation I7 a été retirée alors que le courant sortait encore.
150|Main Contact Failure|CON
151|Brake Switch Failure|MBR
152|Speed Following Error|DEV|Revoir LX14 et la limite de couple.
153|Speed Selection Error|CMD
154|ETS Input Failure|CMD|L'entrée de ralentissement d'extrémité d'urgence est absente.
157|Analog Signal Failure|CMD|Consigne de vitesse analogique absente au démarrage.
158|Unintended Movement|MBR|Mouvement incontrôlé après l'arrêt : arrêter l'ascenseur jusqu'au contrôle du frein.
160|ESD Input Failure|CMD|L'entrée de ralentissement d'urgence est absente.
161|Direction Selection Failure|CMD|Montée I5 et descente I6 présentes ensemble.
162|Drive Enable Switched Off|CMD|I7 a été retirée en marche. Vérifier la chaîne de sécurité et les serrures de porte.
166|Serial Command Speed Error|CMD
168|Rotor Learn Deviation|ENC
169|Rotor Learn COM|ENC
""")
add("Gefran / WEG", "ADL300", "ADL300 Fast installation and commissioning 1S9FNEN", "https://static.weg.net/medias/downloadcenter/h11/hb9/WEG-ADL300-Fast-installations-commissioning-1S9FNEN-en.pdf", "adl300", """
1 OV|Overvoltage|OV
2 UV|Undervoltage|UV
3 GNDF|Ground fault|GF
4 OC|Overcurrent|OC|Voir le menu 17 (régulateur de courant).
5 DES|Desaturation IGBT|SC|Contrôler aussi l'isolement de la résistance de freinage.
6 MUV|MultiUndervolt|UV|Trop de sous-tensions répétées par rapport au nombre permis.
7 MOC|MultiOvercurr|OC|Surintensités répétées en moins de 30 secondes.
8 MDES|MultiDesat|SC
9 HOT|Heatsink OT|OH
10 HSOT|HeatsinkS OTUT|OH|Température IGBT trop élevée ou trop basse.
11 IOT|Intake air OT|OH
12 MOT|Motor OT|MOT
13 DOL|Drive overload|OLI
14 MOL|Motor overload|OLM
15 BOL|Bres overload|BRK
16 PHL|Phase loss|IPH
17 OPTB|Opt Bus fault|COM
18 OPT1|Opt 1 IO fault|OPT
19 OPT2|Opt 2 IO fault|OPT
20 OPTE|Opt Enc fault|OPT
21 EF|External fault|EXT|L'entrée programmée ne reçoit pas le 24 V.
22 SFL|Speed fbk loss|ENC
23 OS|Overspeed|OS
24 SRL|Speed ref loss|DEV|Écart supérieur à 100 rpm.
26 PRR|Power down|UV|Validation donnée alors que la puissance n'est pas alimentée.
27 PHLO|Phaseloss out|OPH
28 OVSF|OV safety|STO
29 SF|Safety failure|STO
30 MOTL|Mot phase loss|OPH
31 ROPC|Rope change|ROPE
33 PLC1|Plc1 à Plc8 fault (33 à 40)|PAR|La signification dépend de l'application ascenseur ; voir le manuel Lift Alarms.
41 WDT|Watchdog|INT
42 TRAP|Trap error|INT
43 SYS|System error|INT
44 USR|User error|INT
45 PE|Param error|PAR
46 LD|Load default|PAR
47 PLCE|Plc cfg error|PAR
""")
add("INVT", "Goodrive300-LIFT", "GD300-LIFT operation manual V1.2", "https://www.invt.com/uploads/file1/20200413/Goodrive300-LIFT%20series%20inverter%20operation%20manual_V1.2.pdf", "f8", """
OUt1|IGBT phase U|SC
OUt2|IGBT phase V|SC
OUt3|IGBT phase W|SC
OV1|Surtension en accélération|OV
OV2|Surtension en décélération|OV
OV3|Surtension à vitesse constante|OV
OC1|Surintensité en accélération|OC
OC2|Surintensité en décélération|OC
OC3|Surintensité à vitesse constante|OC
UV|Sous-tension bus DC|UV
OL1|Surcharge moteur|OLM
OL2|Surcharge variateur|OLI
OL3|Surcharge électrique (pré-alarme)|OLI
SPI|Perte de phase entrée|IPH
SPO|Perte de phase sortie|OPH
OH1|Surchauffe redresseur|OH
OH2|Surchauffe IGBT|OH
EF|Défaut externe|EXT
CE|Communication 485|COM
ItE|Mesure de courant|INT
tE|Auto-réglage moteur|TUN
EEP|EEPROM|MEM
PIDE|Perte retour PID|PID
bCE|Unité de freinage|BRK
END|Temps de marche atteint|SRV
PCE|Communication clavier|KEY
UPE|Chargement paramètres|KEY
DNE|Téléchargement paramètres|KEY
E-DP|PROFIBUS|COM
E-NET|Ethernet|COM
E-CAN|CANopen|COM
ETH1|Court-circuit à la terre 1|GF
ETH2|Court-circuit à la terre 2|GF
dEu|Écart de vitesse|DEV
STo|Désynchronisation|STL
LL|Sous-charge|UL
ENC1O|Codeur déconnecté|ENC
ENC1D|Codeur sens inverse|ENC|Inverser les signaux A et B ou changer le sens du codeur dans les réglages.
ENC1Z|Impulsion Z absente|ENC
ENC1U|Signal U du codeur absent|ENC
OT|Surchauffe moteur|MOT
BAE|Retour frein|MBR
CONE|Retour contacteur|CON
""")
add("Fuji Electric", "FRENIC-Lift LM3", "FRENIC-Lift (LM3) common specifications", "https://www.fujielectric.com/products/drives_inverters/ac_drives_lv/product_series/frenic-liftlm3_common.html", "fujilm3", """
0C1|Surintensité en accélération|OC|Peut aussi apparaître avec un court-circuit ou un défaut de terre en sortie.
0C2|Surintensité en décélération|OC
0C3|Surintensité à vitesse constante|OC
0U1|Surtension en accélération|OV
0U2|Surtension en décélération|OV
0U3|Surtension à vitesse constante|OV
LU|Sous-tension|UV
Lin|Perte de phase entrée|IPH
0PL|Perte de phase sortie|OPH
0H1|Surchauffe radiateur|OH
0H2|Alarme externe (THR)|EXT
0H3|Surchauffe interne|OH
0LU|Surcharge variateur|OLI
0L1|Surcharge moteur (thermique)|OLM
Er1|Mémoire|MEM
Er3|CPU|INT
Er4|Communication bornier|OPT
Er5|Combinaison F42 / L01|PAR
Er6|Erreur d'opération|MBR|Le signal de frein BRKE ne correspond pas à BRKS, ou deux vitesses identiques dans L11 à L18.
Er7|Auto-réglage|TUN
Er8|Communication RS485|COM
ErF|Sauvegarde en sous-tension|MEM
ErH|Matériel interne|INT
ECF|Circuit STO (EN1, EN2)|STO
P9|Rupture câble codeur (PG)|ENC|S'affiche presque comme Pg sur l'écran.
ErE|Écart de vitesse|DEV
PbF|Circuit de charge|CHG
OT|Surcouple|LIM|Réglages E34 et E35.
dbA|Transistor de freinage|BRK
""")
add("Invertek", "Optidrive Elevator Core", "Elevator Core Reference Guide – Fault Code Messages", "https://support.invertekdrives.com/elevator-core/en/fault-code-messages.html", "f5", """
4-20 F|Perte signal 4-20 mA (18)|AI
4-20 I|Courant d'entrée > 25 mA (28)|AI
Ai-Los|Perte entrée analogique (59)|AI
AtF-01|Auto-réglage : résistance déséquilibrée (40)|TUN
AtF-02|Auto-réglage : résistance trop élevée (41)|TUN
AtF-03|Auto-réglage : voie Z absente (42)|TUN
AtF-05|Auto-réglage non convergent (44)|TUN
AtF-06|Offset codeur non mesuré (45)|ENC
Atf-nA|Méthode d'auto-réglage incorrecte (109)|TUN
bF-Err|Surveillance ouverture frein (46)|MBR|Le temps se règle dans P5-05.
bF-Loc|Frein : blocage (47)|MBR|Nombre d'essais P5-06 dépassé. Réarmement par un technicien qualifié seulement.
bUS-01|Liaison module option (60)|OPT
bUS-02|Module option (61)|OPT
bUS-03|Communication interne (62 à 68)|INT
CF-Err|Retour contacteur moteur (96)|CON
CFG-Er|Configuration corrompue (79)|INT
CrFLT|Module codeur : erreur critique (30.03)|ENC
data-E|Mémoire interne (19)|MEM
data-F|Mémoire interne (17)|MEM
Ed-1|EnDat : source lumineuse (30.77)|ENC
Ed-2|EnDat : amplitude faible (30.78)|ENC
Ed-3|EnDat : calcul de position (30.79)|ENC
Ed-4|EnDat : surtension alimentation (30.80)|ENC
Ed-5|EnDat : sous-tension alimentation (30.81)|ENC
Ed-6|EnDat : surintensité alimentation (30.82)|ENC
Ed-7|EnDat : pile à remplacer (30.83)|ENC
Ed-dAt|EnDat : perte de données (30.70)|ENC
Ed-LoS|EnDat : communication (30.72)|ENC
Ed-Pd|Câble codeur trop long (30.71)|ENC|Maximum 100 mètres.
Enc-CF8|Type de codeur non choisi (111)|PAR|Revoir P6-04 et P6-05.
Enc-CL|Module codeur absent (32)|OPT
Enc-Er|Retour codeur (30)|ENC
Enc-PP|Nombre d'impulsions à 0 (99)|PAR|Entrer le nombre d'impulsions dans P6-03.
E-trip|Défaut externe (11)|EXT
FaN-F|Ventilateur (22)|FAN
Flt-dc|Ondulation DC excessive (13)|IPH
F-Ptc|Surchauffe moteur PTC (21)|MOT
F-tY|Sonde moteur KTY (57)|MOT
h O-I|Surintensité instantanée (15)|OC
InLoSS|Perte des 3 phases en marche (102)|IPH
It-trp|Surcharge (04)|OLI
L1-LoS|Phase L1 absente (92)|IPH
L2-LoS|Phase L2 absente (93)|IPH
L3-LoS|Phase L3 absente (94)|IPH
Odr-Er|Ordre de marche incorrect (55)|CMD|STO et le sens de marche doivent arriver avant la consigne de vitesse.
O-heat|Température ambiante élevée (23)|OH
O-I|Surintensité (03)|OC
OI-2|Courant de terre (84)|GF
OI-b|Surintensité freinage (01)|BRK
OI-U|Surintensité phase U (81)|OC
OL-br|Surcharge résistance freinage (02)|BRK
Oph-U|Perte phase moteur U (85)|OPH
Oph-V|Perte phase moteur V (86)|OPH
Oph-wW|Perte phase moteur W (87)|OPH
O-SPd|Survitesse (91)|OS
O-t|Surchauffe radiateur (08)|OH
Ot-br|Surchauffe résistance freinage (58)|BRK
Out-F|Défaut de sortie (26)|OPH
Out-PH|Perte de phase de sortie (49)|OPH
O-Volt|Surtension DC (06)|OV|Vérifier aussi l'équilibrage cabine / contrepoids.
P-ASY|Déséquilibre des phases (95)|IPH
P-def|Paramètres usine chargés (10)|PAR
P-LOss|Perte de phase entrée (14)|IPH
PS-trp|Surintensité module de puissance (05)|SC
SC-Ab|Sin/Cos voies A/B (30.50)|ENC
Sc-F01|Communication Modbus (50)|COM
Sc-F02|Communication CANopen (51)|COM
Sc-F03|Module de communication (52)|OPT
Sc-F04|Carte E/S (53)|OPT
SC-th|Court-circuit thermistance moteur (27)|MOT
Shos|Survitesse moteur (30.01)|OS
Sp-Err|Erreur de vitesse (31)|DEV
Sto-F|Circuit STO (29)|STO|La tension sur STO1 et STO2 doit dépasser 18 V, avec moins de 100 ms d'écart entre les deux.
Sto-L|STO ouvert en marche (101)|STO
Sto-S|État STO (39)|STO|Revoir P11-24.
th-FLt|Thermistance radiateur (16)|INT
UPS-L|Surcharge UPS (110)|OLI|En mode secours ; voir P7-04.
U-t|Sous-température (09)|UT
U-Volt|Sous-tension DC (07)|UV|Normal s'il n'apparaît qu'à la coupure du courant.
""")
add("ABB", "ACL30 (Elevator)", "ACL30 elevator drive User's Manual (B)", "https://library.e.abb.com/public/7c5247ce991b433ab5352a5af8bd70c4/EN_ACL30_elevatordrive_UM_B_A3.pdf", "acl30", """
0001|Overcurrent|OC
0002|DC overvoltage|OV
0003|Device overtemp|OH
0004|Short circuit|SC
0005|DC undervoltage|UV
0006|Earth fault|GF
0007|Fan fault|FAN
0008|IGBT overtemp|OH
0009|BC wiring|BRK
0010|BC short circuit|BRK
0011|BC overheat|BRK
0012|BR overheat|BRK
0013|Curr meas gain|INT
0014|Cable cross con|GF|Câbles d'entrée et de moteur inversés, ou défaut de terre.
0015|Supply phase|IPH
0016|Motor phase|OPH
0017|ID-run fault|TUN
0018|Curr U2 meas|INT
0019|Curr V2 meas|INT
0020|Curr W2 meas|INT
0021|STO1 lost|STO
0022|STO2 lost|STO
0026|Autophasing|TUN
0028|PS comm|INT
0029|In choke temp|OH
0030|External|EXT
0031|Safe torque off|STO
0032|Overspeed|OS
0033|Brake start torque|MBR
0034|Brake not closed|MBR
0035|Brake not open|MBR
0037|NVMEMCORRUPTED|MEM
0038|Option comm loss|OPT
0039|Encoder 1|ENC
0045|Fieldbus comm|COM
0047|Motor overtemp|MOT
0049|AI supervision|AI
0050|Encoder cable|ENC
0057|Forced trip|COM
0058|Fieldbus par error|COM
0061|Speed feedback|ENC
0067|FPGA error 1|INT
0068|FPGA error 2|INT
0069|ADC error|INT
0210|JMU missing|MEM|Vérifier que le module mémoire JMU est en place.
0309|Appl loading|INT
0310|Userset load|PAR
2405|Brake slip (alarme)|MBR|Le frein glisse : arrêter l'ascenseur et contrôler le frein.
2406|LVL time over (alarme)|CMD
""")

# The display shows Turkish text and no number. The printed manual hyphenates "Topraklama Ko-ruma".
add("Hedefsan", "HD Driver", "HD Driver User Manual (TR/EN)", "https://hedefsan.net/assets/dokumanlar/HD-Driver-User-Manual-EN.pdf", "HD-Driver-User-Manual-EN.pdf", """
Aşırı Akım|Surintensité (OverCurrent)|OC|Peut aussi venir d'une phase manquante en sortie ou d'un codeur défectueux.
Akım Sensörü|Capteur de courant (Current Sensor)|INT
Yüksek Isı|Surchauffe variateur (High Temperature)|OH
Frenleme Ünitesi|Unité de freinage (BrakeUnit)|BRK
Yüksek Tork|Couple trop élevé (HighTorque)|OLM|Moteur bloqué, tension d'entrée faible, codeur, ou phase de sortie desserrée.
Hız Sapması|Écart de vitesse (SpeedDeflection)|DEV|Accélération trop courte, charge trop lourde ou courant à vide réglé trop bas.
Yüksek DC Bara|Surtension bus DC (High DC Bara)|OV
Düşük DC Bara|Sous-tension bus DC (Low DC Bara)|UV
Motor Yok|Moteur absent (No Motor)|OPH|Ou puissance du moteur inférieure à 1/20 de celle du variateur.
D.Hız Yüksek Akım|Surintensité à basse vitesse|OC|Revoir la tension réseau, les données du moteur et le temps de décélération.
Enkoder Hatası|Défaut codeur (Encoder Error)|ENC
Dururken A.Akım|Courant présent à l'arrêt (Stationary Over-Current)|CMD|Avec un moteur synchrone : réduire le temps de descente du courant à l'arrêt.
Çalışır.Ters Yön|Rotation inverse pendant la marche|ENC|L'ordre des phases du codeur ne correspond pas au moteur, ou limite de courant trop basse.
Dururken Hız Ters|Vitesse détectée à l'arrêt|MBR|Frein desserré, la cabine glisse : arrêter l'ascenseur et contrôler le frein.
Yanlış.Mot.Fazı|Ordre des phases moteur incorrect (Wrong Motor Phase)|PAR|Corriger le raccordement du câble moteur ou les réglages.
Aynı Yön. Aşırı Hız|Survitesse, même sens|OS|Refaire l'auto-apprentissage si le moteur est synchrone.
T.Yönde A.Hız|Survitesse, sens inverse|OS|Refaire l'auto-apprentissage si le moteur est synchrone.
Motor Yönü Ters|Sens moteur inversé (Motor Direction Reverse)|ENC
Enkoder Hab. Hata|Communication codeur|ENC|Refaire l'auto-apprentissage du codeur après contrôle du câblage.
Motor Kısa Devre|Court-circuit moteur (Motor Short Circuit)|SC
RST Yüks.Voltaj|Tension réseau trop élevée (RST High Voltage)|OV
Enkoder Yok|Codeur absent (No Encoder)|ENC
Hatali Enkoder|Codeur : angle non appris (Faulty Encoder)|TUN|Faire l'auto-apprentissage du codeur.
Motor Asırı Akım|Surcharge / surintensité moteur (Motor Over Current)|OLM
SinCos Enk.Hata|Codeur SinCos|ENC
Giriş Faz Kaybı|Perte de phase d'entrée (Input Phase Missing)|IPH
Aşırı Hız Koruma|Protection survitesse (OverSpeed Protection)|OS
Yüksek H.A.Akım|Surintensité à haute vitesse|OC|Revoir la tension réseau, les données du moteur et le codeur.
Topraklama Koruma|Défaut de terre (Ground Protection)|GF
Dengesiz Çıkış|Sortie déséquilibrée (Unbalance Out)|OPH
Akım Sensörü Arız|Capteur de courant défectueux (Current Sensor Broken)|INT
FrenDirencKDevre|Court-circuit résistance de freinage|BRK
Anlık Aşırı Akım|Surintensité instantanée à l'arrêt (Sudden Over Current)|INT|Courant élevé en sortie variateur arrêté : le manuel demande le contrôle d'un spécialiste.
Giriş Faz Hatası|Chute de tension d'entrée en marche (Input Phase Error)|CHG|Alimentation faible ou relais de précharge défectueux.
""", probe={"Topraklama Koruma": "Topraklama Ko-"})

add("LCM", "iLift (inverter)", "iLift Inverter Hata Kodları (TR)", "https://www.lcmlift.com/upload/dsy_Ilift.Inverter.Hata.Kodlari_1590731793.pdf", "lcm", """
1|Communication (console / clavier)|KEY|Le câble de la console est peut-être débranché. Éteindre puis rallumer le variateur.
2|Communication (console / clavier)|KEY|Le câble de la console est peut-être débranché. Éteindre puis rallumer le variateur.
3|Communication (console / clavier)|KEY|Le câble de la console est peut-être débranché. Éteindre puis rallumer le variateur.
20|Surintensité module|OC
21|Défaut ADC|INT
22|Surchauffe|OH
23|Résistance / unité de freinage|BRK
24|Fusible|INT
25|Couple trop élevé|OLM
26|Écart de vitesse|DEV
27|Surtension bus DC|OV
28|Sous-tension bus DC|UV
29|Perte de phase de sortie|OPH
30|Surintensité à basse vitesse|OC
31|Défaut codeur|ENC
32|Courant présent après l'arrêt|CMD
33|Vitesse inverse pendant la marche|ENC
34|Vitesse non nulle à l'arrêt|MBR|Vérifier d'abord le frein.
35|Ordre des phases moteur incorrect|PAR|Corriger le raccordement du câble moteur ou les réglages.
36|Survitesse, même sens|OS
37|Survitesse, sens inverse|OS
38|Ordre des phases du codeur UVW|ENC
39|Communication codeur|ENC
40|Surintensité abc (instantanée)|OC|Une phase du moteur est peut-être à la terre.
41|Détection du frein|MBR
42|Surtension d'entrée|OV
43|Fil du codeur UVW coupé|ENC
44|Attente (Standby)|INFO
45|Codeur : auto-apprentissage non fait|TUN|Faire l'auto-apprentissage du codeur.
46|Surintensité de sortie (efficace)|OLM
47|Codeur SinCos|ENC
48|Perte de phase d'entrée|IPH
49|Protection survitesse|OS
50|Surintensité à haute vitesse|OC
51|Défaut de terre|GF
52|Condensateur vieilli|INT
53|Défaut externe|EXT
54|Sortie déséquilibrée|OPH
55|Paramètres incorrects|PAR
56|Capteur de courant|INT
57|Court-circuit résistance de freinage|BRK
58|Courant instantané trop élevé à l'arrêt|INT
61|Court-circuit IGBT|SC
63|Chute de tension pendant la marche|CHG|Alimentation faible ou relais de précharge défectueux.
64|Surintensité|OC|Le manuel renvoie aux étapes des défauts 40 à 46.
65|Surintensité|OC|Le manuel renvoie aux étapes des défauts 40 à 46.
""")

add("STEP", "iAStar-S3", "iAStar-S3 Teknik Dökümanı (TR)", "https://www.mrlift.com.tr/iAStar-S3.pdf", "mr_iAStar-S3", """
1|Module de puissance|SC|Court-circuit en sortie, alimentation du module ou température ambiante.
2|Défaut DSP|INT
3|Surchauffe radiateur|OH
4|Unité ou résistance de freinage|BRK
5|Fusible fondu|INT
6|Couple trop élevé|OLM
7|Écart de vitesse|DEV
8|Surtension|OV
9|Sous-tension|UV
10|Perte de phase de sortie|OPH|Apparaît aussi si la puissance du moteur est inférieure à 1/20 de celle du variateur.
11|Surintensité / surcharge moteur|OLM|Le courant du moteur a dépassé 150 % pendant une minute.
12|Défaut codeur (pas de retour)|ENC
13|Courant détecté à l'arrêt|CMD
14|Vitesse inverse pendant la marche|ENC|L'ordre des phases du moteur ne correspond pas au codeur.
15|Vitesse détectée sans ordre de marche|MBR|Frein desserré et ascenseur qui glisse, ou vibration du codeur.
""")

# The guide prints "OC n" / "OU n" with n = 1 acceleration, 2 deceleration, 3 constant speed.
add("Fuji Electric", "FRENIC-Lift (guide 2006)", "FRENIC-Lift Hızlı Devreye Alma Kılavuzu 04/09/06 (TR)", "https://www.mrlift.com.tr/frenic_lift_starting_guide_tr.pdf", "mr_frenic_lift_starting_guide_tr", """
OC1|Surintensité en accélération|OC|Possible aussi : frein resté fermé, ou chaîne de sécurité ou serrure coupée en marche.
OC2|Surintensité en décélération|OC|Possible aussi : frein resté fermé, ou chaîne de sécurité ou serrure coupée en marche.
OC3|Surintensité à vitesse constante|OC|Possible aussi : frein resté fermé, ou chaîne de sécurité ou serrure coupée en marche.
OU1|Surtension en accélération|OV|Vérifier aussi la masse du contrepoids.
OU2|Surtension en décélération|OV|Vérifier aussi la masse du contrepoids.
OU3|Surtension à vitesse constante|OV|Vérifier aussi la masse du contrepoids.
LU|Sous-tension|UV
Lin|Perte de phase d'entrée|IPH
OH1|Surchauffe radiateur|OH
OH2|Alarme externe (THR)|EXT
OH3|Surchauffe interne|OH
OH4|Surchauffe moteur (PTC)|MOT|Réglage H26.
PG|Défaut codeur|ENC|Le frein est peut-être fermé ou le moteur bloqué.
ErE|Écart de vitesse|DEV|Réglages L90, L91, L92 et résolution du codeur L02.
OL1|Surcharge moteur 1|OLM|Réglages F10 à F12.
OLU|Surcharge variateur|OLI|Réglages F09 et F26.
Er1|Mémoire|MEM
Er2|Communication console|KEY
Er3|CPU|INT
Er4|Communication carte option|OPT
Er5|Carte option|OPT
Er6|Erreur d'opération|MBR|Revoir les vitesses L11 à L18, le signal de frein BRKE et le temps L84.
Er7|Auto-réglage|TUN
Er8|Communication RS485|COM
OS|Survitesse|OS|La vitesse a dépassé 1,2 fois F03. Revoir P01 et L02.
""", probe={**{f"OC{n}": "OC n" for n in (1, 2, 3)}, **{f"OU{n}": "OU n" for n in (1, 2, 3)}})
