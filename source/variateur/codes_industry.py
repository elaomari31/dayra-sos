"""General-purpose drives. Lines: code|nom|family|note (note optional)."""
S = []
def add(brand, series, title, url, src, text, **k):
    S.append(dict(brand=brand, series=series, doc=title, url=url, src=src, text=text, lift=False, **k))

INVT = """
OUt1|IGBT phase U|SC
OUt2|IGBT phase V|SC
OUt3|IGBT phase W|SC
OC1|Surintensité en accélération|OC
OC2|Surintensité en décélération|OC
OC3|Surintensité à vitesse constante|OC
OV1|Surtension en accélération|OV
OV2|Surtension en décélération|OV
OV3|Surtension à vitesse constante|OV
UV|Sous-tension bus DC|UV
OL1|Surcharge moteur|OLM
OL2|Surcharge variateur|OLI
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
OL3|Surcharge électronique (pré-alarme)|OLI
PCE|Communication clavier|KEY
UPE|Chargement paramètres|KEY
DNE|Téléchargement paramètres|KEY
ETH1|Court-circuit à la terre 1|GF
ETH2|Court-circuit à la terre 2|GF
dEu|Écart de vitesse|DEV
STo|Désynchronisation moteur synchrone|STL
LL|Sous-charge|UL
PoFF|Coupure d'alimentation|UV|Normal à la coupure du courant.
"""
add("INVT", "Goodrive20", "GD20 Series VFD Manual V1.9", "https://www.invt.com/uploads/file1/20230629/GD20%20Series%20VFD%20Manual_V1.9.pdf", "gd20", INVT)
add("INVT", "Goodrive200A", "GD200A Series VFD Manual", "https://www.invt.com/uploads/file1/20210408/GD200A%20Series%20VFD%20Manual.pdf", "gd200a", INVT)
add("INVT", "Goodrive350A", "GD350A Series VFD Manual", "https://www.invt.com/uploads/file1/20200901/GD350A%20Series%20VFD%20Manual.pdf", "gd350a", INVT + """
ENC1O|Codeur déconnecté|ENC
ENC1D|Codeur sens inverse|ENC
ENC1Z|Impulsion Z absente|ENC
OT|Surchauffe moteur|MOT
STO|Safe torque off|STO
STL1|Canal STO 1|STO
STL2|Canal STO 2|STO
STL3|Circuit STO interne|INT|Remplacer la carte de commande.
CrCE|CRC mémoire flash|INT|Remplacer la carte de commande.
E-Err|Type de carte d'extension|OPT
F1-Er|Carte slot 1 non reconnue|OPT
F2-Er|Carte slot 2 non reconnue|OPT
F3-Er|Carte slot 3 non reconnue|OPT
C1-Er|Communication carte slot 1|OPT
C2-Er|Communication carte slot 2|OPT
C3-Er|Communication carte slot 3|OPT
E-DP|PROFIBUS|COM
E-NET|Ethernet|COM
E-CAN|CANopen|COM
E-PN|PROFINET|COM
E-CAT|EtherCAT|COM
E-BAC|BACnet|COM
E-EIP|EtherNet/IP|COM
""")
add("Siemens", "SINAMICS V20", "V20 Compact Operating Instructions 12/2024", "https://cache.industry.siemens.com/dl/files/915/109977915/att_1309695/v1/V20_cmpct_op_instr_1224_en-US.pdf", "v20", """
F1|Surintensité|OC|Revoir P0307, P0350, P1120 et P1312.
F2|Surtension|OV|Augmenter P1121 et activer P1240.
F3|Sous-tension|UV
F4|Surchauffe variateur|OH
F5|Surcharge I²t variateur|OLI
F6|Température puce|OH
F11|Surchauffe moteur|MOT
F12|Signal température variateur perdu|INT
F20|Ondulation DC trop élevée|IPH
F23|Ondulation courant de sortie|OPH|Revoir P0296 et les oscillations du moteur.
F26|Erreur interne|INT
F35|Trop de redémarrages automatiques|LIM|Revoir P1211 et chercher le défaut d'origine.
F41|Identification moteur|TUN|Revoir P0304 à P0311 et le couplage étoile ou triangle.
F51|EEPROM paramètres|MEM|Réglages d'usine : P0970.
F52|Logiciel variateur|INT
F60|Timeout ASIC|INT
F61|Clonage carte SD échoué|MEM|Utiliser une carte FAT16 ou FAT32.
F62|Contenu clonage invalide|MEM
F63|Contenu clonage incompatible|PAR
F64|Clonage automatique au démarrage|PAR|Retirer la carte ou mettre P8458 = 0.
F70|Communication module E/S|OPT
F71|Consigne USS (RS232)|COM
F72|Consigne USS/MODBUS (RS485)|COM
F80|Signal entrée analogique perdu|AI
F85|Défaut externe|EXT|Revoir P2106.
F100|Watchdog|INT
F101|Débordement de pile|INT
F200|Erreur de script|PAR
F221|Retour PID sous le minimum|PID|Revoir P2268.
F222|Retour PID au-dessus du maximum|PID|Revoir P2267.
F350|Vecteur de configuration|INT
F395|Confirmation en attente|PAR
F410|Protection cavitation|PID|Revoir P2361.
F452|Surveillance de charge|UL|Revoir P2182 à P2192.
A501|Limitation de courant (alarme)|OC
A502|Limite de surtension (alarme)|OV
A503|Limite de sous-tension (alarme)|UV
A504|Surchauffe variateur (alarme)|OH
A505|Surcharge I²t variateur (alarme)|OLI
A506|Température jonction IGBT (alarme)|OLI
A507|Signal température perdu (alarme)|INT
A511|Surchauffe moteur I²t (alarme)|OLM
A523|Ondulation courant de sortie (alarme)|OPH
A535|Surcharge résistance de freinage|BRK
A541|Identification moteur en cours|INFO
A600|Dépassement RTOS|INT
A910|Régulateur Vdc_max désactivé|OV
A911|Régulateur Vdc_max actif|OV
A912|Régulateur Vdc_min actif|UV
A921|Sortie analogique mal paramétrée|PAR
A922|Aucune charge sur le variateur|OPH
A923|JOG gauche et droite ensemble|CMD
A930|Cavitation (alarme)|PID
A936|Autotuning PID en cours|INFO
A952|Surveillance de charge (alarme)|UL
""")
add("ABB", "ACS580", "ACS580 standard control program firmware manual (G)", "https://library.e.abb.com/public/98541e3698b4490b8bf7b6b38ad34bdf/EN_ACS580_standard_control_program_FW_G_A5.pdf", "abb580", """
1080|Backup/Restore timeout|KEY
1081|Rating ID fault|INT
2281|Calibration courant|INT|Refaire l'étalonnage depuis 99.13.
2310|Overcurrent|OC
2330|Earth leakage|GF
2340|Short circuit|SC
2381|IGBT overload|OLI
3130|Input phase loss|IPH
3181|Wiring or earth fault|GF|Câbles d'entrée et de moteur peut-être inversés.
3210|DC link overvoltage|OV
3220|DC link undervoltage|UV
3381|Output phase loss|OPH
4110|Control board temperature|OH
4210|IGBT overtemperature|OH
4290|Cooling|OH
42F1|IGBT temperature|OH
4310|Excess temperature|OH
4380|Excess temperature difference|OH
4981|External temperature 1|MOT|Revoir 35.02.
4982|External temperature 2|MOT|Revoir 35.03.
4990|CPTC-02 not found|OPT
4991|Safe motor temperature|MOT
5080|Fan|FAN
5081|Auxiliary fan broken|FAN
5090|STO hardware failure|STO
5091|Safe torque off|STO
5092|PU logic error|INT
5093|Rating ID mismatch|INT
5094|Measurement circuit temperature|INT
5089|SMT circuit malfunction|STO
5098|I/O communication loss|INT
50A0|Fan stuck|FAN
5681|PU communication|INT
5682|Power unit lost|INT
5691|Measurement circuit ADC|INT
5692|PU board powerfail|PSU
5693|Measurement circuit DFF|INT
5697|Charging feedback|CHG
5698|Unknown PU fault|INT
6181|FPGA version incompatible|INT
6200|Checksum mismatch|PAR
6306|FBA A mapping file|INT
6481|Task overload|INT
6487|Stack overflow|INT
64A1|Internal file load|INT
64A4|Rating ID fault|INT
64A6|Adaptive program|PAR
64B1|Internal SSW fault|INT
64B2|User set fault|PAR
64B3|Macro parameterization|PAR
64E1|Kernel overload|INT
6581|Parameter system|MEM|Essayer la sauvegarde avec 96.07.
6591|Backup/Restore timeout|KEY
65A1|FBA A parameter conflict|COM
6681|EFB comm loss|COM
6682|EFB config file|COM
6683|EFB invalid parameterization|COM|Revoir le groupe 58.
6684|EFB load fault|COM
7081|Control panel loss|KEY
7082|I/O module comm loss|OPT
7085|Incompatible option module|OPT
7086|AI overvoltage|AI
7121|Motor stall|STL
7122|Motor overload|OLM
7181|Brake resistor|BRK
7183|BR excess temperature|BRK
7191|BC short circuit|BRK
7192|BC IGBT excess temperature|BRK
7310|Overspeed|OS
73B0|Emergency ramp failed|LIM
73F0|Overfrequency|OS
7510|FBA A communication|COM
8001|ULC underload|UL
8002|ULC overload|OLM
80A0|AI supervision|AI
80B0|Signal supervision 1|LIM
9081|External fault 1|EXT
9082|External fault 2|EXT
9083|External fault 3|EXT
9084|External fault 4|EXT
9085|External fault 5|EXT
D404|Running dry|UL
FA81|Safe torque off 1|STO
FA82|Safe torque off 2|STO
FF61|ID run|TUN
FF63|STO diagnostics|INT
FF81|FB A force trip|COM
FF8E|EFB force trip|COM
""")
add("ABB", "ACS880", "ACS880 primary control program firmware manual (A)", "https://library.e.abb.com/public/a070a82cb11e47f3b867ff33520c3ced/EN_ACS880_FW_Man_A.pdf", "abb880", """
2281|Calibration|INT
2310|Overcurrent|OC
2330|Earth leakage|GF
2340|Short circuit|SC
2381|IGBT overload|OLI
3130|Input phase loss|IPH
3180|Charge relay lost|CHG
3181|Cross connection|GF|Câbles d'entrée et de moteur peut-être inversés.
3210|DC link overvoltage|OV
3220|DC link undervoltage|UV
3291|DC voltage difference|INT
3381|Output phase loss|OPH
3385|Autophasing|TUN
4210|IGBT overtemperature|OH
4290|Cooling|OH
42F1|IGBT temperature|OH
4310|Excess temperature|OH
4380|Excess temperature difference|OH
4981|External temperature|MOT|Revoir 35.02 et 35.03.
5080|Fan|FAN
5090|STO hardware failure|STO
5091|Safe torque off|STO
5681|PU communication|INT
5682|Power unit lost|INT
5690|PU communication internal|INT
5691|Measurement circuit ADC|INT
5692|PU board powerfail|PSU
5693|Measurement circuit DFF|INT
6306|FBA A mapping file|INT
6481|Task overload|INT
6487|Stack overflow|INT
64A1|Internal file load|INT
64A2|Internal record load|INT
64A3|Application loading|INT
64E1|Kernel overload|INT
6581|Parameter system|MEM
65A1|FBA A parameter conflict|COM
6682|Text 32-bit table|INT
6683|Text 64-bit table|INT
6685|Text file overflow|INT
6881|Text data overflow|INT
7080|Option module comm loss|OPT
7081|Panel loss|KEY
7121|Motor stall|STL
7181|Brake resistor|BRK
7183|BR excess temperature|BRK
7184|Brake resistor wiring|BRK
7191|BC short circuit|BRK
7192|BC IGBT excess temperature|BRK
71A2|Mechanical brake closing failed|MBR|Revoir le groupe 44.
71A3|Mechanical brake opening failed|MBR|Revoir le groupe 44.
71A5|Mechanical brake opening not allowed|MBR|Conditions d'ouverture du frein non réunies ; voir 44.11.
7301|Motor speed feedback|ENC|Revoir 90.41.
7310|Overspeed|OS
7380|Encoder internal|INT
7381|Encoder 1|ENC
7391|Encoder 2|ENC
73A0|Speed feedback configuration|PAR|Revoir le groupe 90.
73A1|Load speed feedback|ENC|Revoir 90.51.
7510|FBA A communication|COM
9081|External fault 1|EXT
FA81|Safe torque off 1|STO
FA82|Safe torque off 2|STO
FF61|ID run|TUN
FF81|FB A force trip|COM
FF82|FB B force trip|COM
FF8E|EFB force trip|COM
""")
add("Danfoss", "VLT AutomationDrive FC 301/302", "FC 301/302 Operating Guide 0.25–75 kW", "https://assets.danfoss.com/documents/latest/275811/AQ267037727118en-US0801.pdf", "fc302", """
1|10 Volts low|PSU|La borne 50 est surchargée ou en court-circuit.
2|Live zero error|AI
6|DC link voltage low|UV
7|DC overvoltage|OV
8|DC under voltage|UV
9|Inverter overload|OLI
10|Motor overload temperature|OLM
11|Motor thermistor overtemp|MOT
12|Torque limit|LIM
13|Over current|OC
14|Earth fault|GF
15|Hardware mismatch|OPT
16|Short circuit|SC
17|Control word timeout|COM
20|Temp. input error|MOT
21|Parameter error|PAR
22|Hoist mechanical brake|MBR
23|Internal fan fault|FAN
24|External fan fault|FAN
25|Brake resistor short circuit|BRK
26|Brake resistor power limit|BRK
27|Brake chopper fault|BRK
28|Brake check failed|BRK
29|Heat sink temp|OH
30|Motor phase U missing|OPH
31|Motor phase V missing|OPH
32|Motor phase W missing|OPH
33|Inrush fault|CHG
34|Fieldbus communication fault|COM
35|Option fault|OPT
36|Mains failure|UV
37|Phase imbalance|INT
38|Internal fault|INT
39|Heat sink sensor|INT
40|Overload of digital output 27|PSU
41|Overload of digital output 29|PSU
43|Ext. supply|PSU
45|Earth fault 2|GF
46|Power card supply|PSU
47|24 V supply low|PSU
48|1.8 V supply low|INT
49|Speed limit|LIM
50|AMA calibration failed|TUN
51|AMA check Unom and Inom|TUN
52|AMA low Inom|TUN
53|AMA motor too big|TUN
54|AMA motor too small|TUN
55|AMA parameter out of range|TUN
56|AMA interrupted by user|TUN
57|AMA internal fault|TUN
58|AMA internal fault|TUN
59|Current limit|LIM
60|External interlock|EXT
61|Feedback error|ENC
62|Output frequency at maximum limit|LIM
63|Mechanical brake low|MBR
64|Voltage limit|LIM
65|Control card over temperature|OH
66|Heat sink temperature low|UT
67|Option module configuration changed|OPT
68|Safe Stop activated|STO
69|Power card temperature|OH
70|Illegal FC configuration|INT
71|PTC 1 safe stop|MOT
72|Dangerous failure|STO
73|Safe Stop auto restart|STO
77|Reduced power mode|INFO
78|Tracking error|DEV
79|Illegal power section configuration|INT
80|Drive initialised to default|PAR
84|No safety option|OPT
88|Option detection|OPT
89|Mechanical brake sliding|MBR
90|Feedback monitor|ENC
99|Locked rotor|STL
104|Mixing fan fault|FAN
122|Mot. rotat. unexp.|LIM|Le moteur tourne alors qu'il devrait être à l'arrêt.
250|New spare part|INT
251|New typecode|INT
""")
add("SEW-Eurodrive", "MOVITRAC B", "MOVITRAC B – List of faults F00–F113", "https://download.sew-eurodrive.com/download/html/31960413/en-EN/14374155.html", "sewb", """
01|Surintensité|OC
03|Défaut de terre|GF
04|Hacheur de freinage|BRK
06|Perte de phase réseau|IPH
07|Surtension circuit intermédiaire|OV
08|Surveillance de vitesse|DEV|Revoir P500 à P503. En levage, ne pas régler un temps long.
09|Mise en service absente|PAR
10|IPOS-ILLOP|PAR
11|Surtempérature|OH
25|EEPROM|MEM
26|Borne externe|EXT
31|Sonde TF/TH moteur|MOT
32|Débordement index IPOS|PAR
34|Timeout rampe|LIM|Allonger la rampe.
35|Mode Ex-e|PAR
36|Option manquante|OPT
37|Watchdog système|INT
38|Logiciel système|INT
43|Timeout RS485|COM
44|Charge de l'appareil|OLI
45|Initialisation|INT
47|Timeout bus système 1|COM
77|Mot de commande IPOS|INT
80|Test RAM|INT
81|Condition de démarrage (levage)|TUN
82|Sortie ouverte (levage)|OPH
84|Protection moteur|OLM
94|Somme EEPROM|MEM
97|Erreur de copie|PAR
98|CRC flash|INT
101|Capteur de vibration|EXT
106|Usure du frein|MBR
110|Protection Ex-e|LIM
111|Bus système SBus|COM
113|Rupture fil entrée analogique|AI
""")
add("SEW-Eurodrive", "MOVITRAC LTE-B+", "MOVITRAC LTE-B+ Product Manual 03/2024", "https://download.sew-eurodrive.com/download/pdf/31965822.pdf", "sewlte", """
4-20 F|Perte signal 4-20 mA|AI
AtF-01|Résistance stator déséquilibrée|TUN
AtF-02|Résistance stator trop élevée|TUN
AtF-03|Inductance trop faible|TUN
AtF-04|Inductance trop élevée|TUN
AtF-05|Auto-réglage non convergent|TUN
dAtA-E|Mémoire interne (DSP)|MEM
dAtA-F|Mémoire interne (IO)|MEM
E-triP|Défaut externe (entrée 3)|EXT
Err-SC|Communication console|KEY
F-PTC|Sonde moteur|MOT
FAN-F|Ventilateur interne|FAN
FLt-dc|Ondulation DC|IPH
I.t-trp|Surcharge I²t|OLM
O-I|Surintensité|OC
hO-I|Surintensité matérielle|SC
O-hEAt|Température ambiante|OH
O-t|Surchauffe radiateur|OH
O-Volt|Surtension DC|OV
OI-b|Surintensité freinage|BRK
OL-br|Surcharge résistance freinage|BRK
Out-F|Étage de sortie|SC
P-LOSS|Perte de phase entrée|IPH
P-dEF|Réglages usine restaurés|PAR
PS-trP|Étage de puissance|SC
SC-F01|Communication Modbus|COM
SC-F02|Communication SBus / CANopen|COM
SC-FLt|Défaut interne|INT
SC-trP|Échec de communication|COM
SC-OBS|Perte de communication entre appareils|COM
StoP|Variateur non validé|INFO|Donner l'ordre de validation (enable).
th-Flt|Thermistance radiateur|INT
type-f|Module de paramètres incompatible|OPT
U-t|Sous-température|UT|Inférieure à -20 °C.
U-Volt|Sous-tension DC|UV|Normal à la coupure du courant.
""")
MITSU = """
E.OC1|Surintensité en accélération|OC
E.OC2|Surintensité à vitesse constante|OC
E.OC3|Surintensité en décélération|OC
E.OV1|Surtension en accélération|OV|Ici, il est conseillé de raccourcir l'accélération si la charge descend, et d'activer Pr.882 à Pr.886.
E.OV2|Surtension à vitesse constante|OV
E.OV3|Surtension en décélération|OV
E.THT|Surcharge variateur|OLI
E.THM|Surcharge moteur|OLM|Revoir Pr.9 et Pr.71.
E.FIN|Surchauffe radiateur|OH
E.IPF|Coupure brève du réseau|UV
E.UVT|Sous-tension|UV
E.ILF|Perte de phase entrée|IPH
E.OLT|Arrêt par prévention de calage|STL
E.SOT|Perte de synchronisme|STL
E.LUP|Limite supérieure de charge|LIM
E.LDN|Limite inférieure de charge|UL
E.GF|Défaut de terre en sortie|GF
E.LF|Perte de phase sortie|OPH
E.OHT|Relais thermique externe|MOT
E.PTC|Thermistance PTC|MOT
E.OPT|Carte option|OPT
E.PE|Mémoire paramètres|MEM
E.PE2|Mémoire paramètres|MEM
E.PE6|Mémoire interne|MEM
E.PUE|Console déconnectée|KEY
E.RET|Nombre de redémarrages dépassé|LIM|Chercher le défaut d'origine qui s'est répété.
E.CPU|CPU|INT
E.5|CPU|INT
E.6|CPU|INT
E.7|CPU|INT
E.CTE|Court-circuit alimentation console / RS-485|PSU
E.P24|Alimentation 24 VDC|PSU
E.CDO|Courant de sortie anormal|LIM
E.IOH|Circuit limiteur de charge|CHG
E.SER|Communication variateur|COM
E.AIE|Entrée analogique|AI
E.USB|Communication USB|COM
E.SAF|Circuit de sécurité|STO
E.PBT|Circuit interne|INT
E.13|Circuit interne|INT
E.OS|Survitesse|OS
E.IAH|Température interne anormale|OH
E.LCI|Perte entrée 4 mA|AI
E.PCH|Pré-remplissage (pompe)|PID
E.PID|Signal PID|PID
E.EHR|Communication Ethernet|COM
E.16|Défaut défini par le programme PLC (E.16 à E.20)|PAR
E.1|Carte option (E.1 à E.3)|OPT
OL|Prévention de calage (surintensité)|LIM
oL|Prévention de calage (surtension)|LIM
TH|Pré-alarme thermique|OLM
PS|Arrêt par la console (PU stop)|INFO|Arrêt par la touche STOP de la console.
CP|Copie de paramètres|PAR
SA|Arrêt de sécurité|STO
MT1|Signal de maintenance (MT1 à MT3)|SRV
UF|Hôte USB|COM
CF|Marche pendant défaut de communication|COM
ED|Marche d'urgence active|INFO
LDF|Avertissement de charge|LIM
EHR|Communication Ethernet|COM
"""
add("Mitsubishi Electric", "FR-A800", "FR-A800 Series – Protective functions", "https://www.mitsubishielectric.com/fa/products/drv/inv/pmerit/fr_a/fr_a800/fault.html", "fra800", MITSU + """E.BE|Transistor de freinage|BRK
E.OP1|Carte communication (E.OP1 à E.OP3)|OPT
E.OSD|Écart de vitesse|DEV
E.ECT|Perte signal codeur|ENC
E.OD|Erreur de position excessive|DEV
E.ECA|Codeur d'orientation sans signal|ENC
E.EP|Phase codeur|ENC
E.MP|Position des pôles inconnue|ENC
E.MB1|Séquence de frein (E.MB1 à E.MB7)|MBR
E.EF|Défaut externe|EXT
E.11|Décélération en rotation inverse|LIM
RB|Pré-alarme freinage|BRK
SL|Limitation de vitesse active|LIM
HP1|Retour à l'origine (HP1 à HP3)|PAR
""")
add("Mitsubishi Electric", "FR-F800", "FR-F800 Series – Protective functions", "https://www.mitsubishielectric.com/fa/products/drv/inv/pmerit/fr_f/fr_f800/fault.html", "frf800", MITSU + """E.BE|Circuit interne / freinage|INT
E.OP1|Carte communication|OPT
""")
add("LS Electric", "S100", "LSLV-S100 User Manual", "https://www.wolfautomation.com/media/pdf/ac-drives/lsis/lsis-sonehund-thirty-seventyfive-easymanual.pdf", "ls75", """
Over Load|Surcharge moteur|OLM|Revoir PRT-21.
Under Load|Sous-charge|UL
Over Current1|Surintensité|OC
Over Current2|Court-circuit|SC
Over Voltage|Surtension|OV
Low Voltage|Sous-tension|UV
Low Voltage2|Sous-tension en marche|UV
Ground Trip|Défaut de terre|GF
E-Thermal|Thermique moteur|OLM|Revoir PRT-40.
Inverter OLT|Surcharge variateur|OLI
No Motor|Moteur absent|OPH
Over Heat|Surchauffe|OH
External Trip|Défaut externe|EXT
BX|Blocage de sortie par entrée|EXT
H/W-Diag|Matériel (EEPROM, ADC, watchdog)|INT
NTC Open|Sonde IGBT|INT
Fan Trip|Ventilateur|FAN
Pre-PID Fail|Pré-PID|PID
Ext-Brake|Frein externe|MBR
Option Trip-1|Carte option|OPT
IO Board Trip|Carte E/S|OPT
""")
add("WEG", "CFW500", "CFW500 Programming Manual", "https://cdn.automationdirect.com/static/manuals/wegdrives/cfw500_programming.pdf", "cfw500", """
A0046|Surcharge moteur (alarme)|OLM|Revoir P0156, P0157 et P0158.
A0047|Surcharge IGBT (alarme)|OLI
A0050|Température module (alarme)|OH
A0090|Alarme externe|EXT
A0098|Auto-réglage interrompu|TUN
A0128|Timeout série|COM|Revoir P0314.
A0133|CAN sans alimentation|COM
A0134|CAN Bus Off|COM
A0152|Température interne élevée|OH
A0160|Arrêt sûr actif (STO)|STO
A0163|Signal 4-20 mA|AI
A0168|Erreur de vitesse|DEV
F0006|Déséquilibre ou perte de phase réseau|IPH
F0021|Sous-tension DC|UV
F0022|Surtension DC|OV
F0031|Communication module enfichable|OPT
F0033|Résistance stator (P0409)|TUN
F0048|Surcharge IGBT|OLI
F0051|Surchauffe IGBT|OH
F0068|Surchauffe moteur|MOT
F0070|Surintensité / court-circuit|SC
F0072|Surcharge moteur|OLM
F0074|Courant de terre|GF
F0076|Connexion moteur|OPH
F0078|Surchauffe moteur (PTC)|MOT
F0079|Signaux codeur absents|ENC
F0080|Watchdog CPU|INT
F0084|Autodiagnostic|INT
F0085|Module enfichable|OPT
F0091|Défaut externe|EXT
F0150|Survitesse|OS
F0153|Température interne|OH
F0158|Version logiciel module|OPT
F0160|Relais STO|STO
F0169|Erreur de vitesse|DEV
F0179|Ventilateur|FAN
F0182|Retour d'impulsions|INT
F0228|Communication série|COM
F0233|CAN sans alimentation|COM
F0234|CAN Bus Off|COM
F0235|CANopen|COM
F0236|DeviceNet maître inactif|COM
F0237|DeviceNet timeout|COM
F0238|Profibus mode Clear|COM
F0239|Profibus hors ligne|COM
F0240|Module Profibus|OPT
F0700|Communication IHM distante|KEY
F0767|Pompe à sec|UL
F0769|Courroie cassée|UL
""")
def _cfw11m():
    """CFW-11M power books: 5 books x 3 phases, temperature, overload then current unbalance."""
    out, t, o, u = [], 300, 345, 390
    for book in range(1, 6):
        for ph in "UVW":
            out += [f"A{t}|Température IGBT {ph} book {book} (alarme)|OH", f"F{t+1}|Surchauffe IGBT {ph} book {book}|OH",
                    f"A{o}|Charge IGBT {ph} book {book} (alarme)|OLI", f"F{o+1}|Surcharge IGBT {ph} book {book}|OLI",
                    f"A{u}|Déséquilibre courant {ph} book {book}|INT|Vérifier le raccordement du module de puissance aux barres DC."]
            t += 3; o += 3; u += 1
    return "\n".join(out)
add("WEG", "CFW11", "CFW11 Programming Manual 0899.5620", "https://static.weg.net/medias/downloadcenter/h00/h0c/WEG-CFW11-programming-manual-0899.5620-en.pdf", "cfw11", """
F006|Déséquilibre ou perte de phase réseau|IPH
F021|Sous-tension DC|UV
F022|Surtension DC|OV
F028|Temps d'arrêt moteur dépassé|LIM
F030|Désaturation IGBT U|SC
F034|Désaturation IGBT V|SC
F038|Désaturation IGBT W|SC
F042|IGBT de freinage|BRK
A046|Charge moteur élevée (alarme)|OLM|Revoir P0156, P0157 et P0158.
A047|Surcharge IGBT (alarme)|OLI
F048|Surcharge IGBT|OLI
A050|Température IGBT U (alarme)|OH
F051|Surchauffe IGBT U|OH
A053|Température IGBT V (alarme)|OH
F054|Surchauffe IGBT V|OH
A056|Température IGBT W (alarme)|OH
F057|Surchauffe IGBT W|OH
F065|Signal codeur|ENC
F066|Signal codeur|ENC
F067|Codeur ou moteur inversé|ENC|Inverser les signaux du codeur ou deux phases du moteur.
F070|Surintensité / court-circuit|SC
F071|Surintensité de sortie|OC
F072|Surcharge moteur|OLM
F074|Défaut de terre|GF
F076|Déséquilibre courant moteur|OPH
F077|Surcharge résistance de freinage|BRK
F078|Surchauffe moteur|MOT
F079|Signaux codeur absents|ENC
F080|Watchdog CPU|INT
F082|Copie de paramètres|KEY
F084|Autodiagnostic|INT
A088|Communication console perdue|KEY
A090|Alarme externe|EXT
F091|Défaut externe|EXT
F099|Offset courant invalide|INT
A110|Température moteur (alarme)|MOT
A128|Timeout série|COM
A129|Anybus hors ligne|COM
A130|Accès Anybus|OPT
A133|CAN sans alimentation|COM
A134|Bus Off|COM
A135|CANopen|COM
A136|Maître inactif|COM
A137|DeviceNet timeout|COM
A138|Profibus mode Clear|COM
A139|Profibus hors ligne|COM
A140|Module Profibus|OPT
F150|Survitesse|OS
F151|Mémoire FLASH|MEM
A152|Température interne (alarme)|OH
F153|Surchauffe interne|OH
A155|Sous-température (alarme)|UT
F156|Sous-température|UT
F160|Relais STO|STO
F161|Timeout PLC11|OPT
A162|Firmware PLC incompatible|OPT
A163|Rupture fil AI1|AI
A164|Rupture fil AI2|AI
A165|Rupture fil AI3|AI
A166|Rupture fil AI4|AI
F174|Ventilateur gauche|FAN
F175|Ventilateur central|FAN
F176|Ventilateur droit|FAN
A177|Remplacement ventilateur|SRV
F178|Vitesse ventilateur (alarme)|FAN
F179|Vitesse ventilateur|FAN
A181|Horloge invalide|PAR
F182|Retour d'impulsions|INT
F183|Surcharge IGBT et température|OLI
F185|Contacteur de précharge|CHG
F186|Température capteur 1 (F186 à F190 : capteurs 1 à 5)|MOT
A191|Alarme capteur 1 (A191 à A195 : capteurs 1 à 5)|MOT
A196|Câble capteur 1 (A196 à A200 : capteurs 1 à 5)|MOT
F228|Communication série|COM
F229|Anybus hors ligne|COM
F230|Accès Anybus|OPT
F233|CAN sans alimentation|COM
F234|Bus Off|COM
F235|CANopen|COM
F236|Maître inactif|COM
F237|DeviceNet timeout|COM
F238|Profibus mode Clear|COM
F239|Profibus hors ligne|COM
F240|Module Profibus|OPT
F410|Défaut externe IPS|EXT
F414|Redresseur externe|IPH
A700|IHM détachée (alarme)|KEY
F701|IHM détachée|KEY
A702|Variateur désactivé|CMD
A704|Deux mouvements activés|PAR
A706|Référence de vitesse non programmée|PAR
A708|Application SoftPLC arrêtée|PAR
""" + _cfw11m())
add("WEG", "CFW300", "CFW300 Quick Parameter Reference", "https://static.weg.net/medias/downloadcenter/hc0/hb6/WEG-CFW300-quick-parameter-reference-10003325123-en-es-pt.pdf", "cfw300", """
A046|Surcharge moteur (alarme)|OLM|Revoir P156.
A050|Température IGBT (alarme)|OH
F021|Sous-tension DC|UV
F022|Surtension DC|OV
F051|Surchauffe IGBT|OH
F070|Surintensité / court-circuit|SC
F072|Surcharge moteur|OLM|Revoir P156, P157 et P158.
F084|Autodiagnostic|INT
""", partial=True)
add("Fuji Electric", "FRENIC-Multi", "FRENIC-Multi Instruction Manual INR-SI47-1204b-E", "https://americas.fujielectric.com/files/Multi%20INR-SI47-1204b-E.pdf", "fujimulti", """
0C1|Surintensité en accélération|OC
0C2|Surintensité en décélération|OC
0C3|Surintensité à vitesse constante|OC
0U1|Surtension en accélération|OV
0U2|Surtension en décélération|OV
0U3|Surtension à vitesse constante|OV
LU|Sous-tension|UV
Lin|Perte de phase entrée|IPH
0H1|Surchauffe radiateur|OH
0H4|Sonde PTC moteur|MOT
dbH|Surchauffe résistance de freinage|BRK
0LU|Surcharge variateur|OLI
Er1|Mémoire|MEM
Er3|CPU|INT
Er4|Communication carte option|OPT
Er5|Carte option|OPT
Er7|Auto-réglage|TUN
Er8|Communication RS-485|COM
ErF|Sauvegarde en sous-tension|MEM
Err|Alarme de test (Mock alarm)|INFO
CoF|Rupture fil retour PID|PID
""", partial=True, ci=True)
# Read only as excerpts of the manufacturer document in search results, not opened.
add("Yaskawa", "A1000", "A1000 Technical Manual (extrait)", "https://www.manualslib.com/manual/1288642/Yaskawa-A1000.html?page=342", None, """
oC|Surintensité|OC
ov|Surtension DC|OV|Seuil d'environ 410 V en classe 200 V et 820 V en classe 400 V.
Uv1|Sous-tension DC|UV|Seuil réglé dans L2-05 : environ 190 V en classe 200 V et 380 V en classe 400 V.
oL1|Surcharge moteur|OLM|Attendre que U4-16 passe sous 100 avant de réarmer.
""", partial=True)
add("Schneider Electric", "Altivar 320", "FAQ Schneider FA336832 / FA369087 (extrait)", "https://www.se.com/ww/en/faqs/FA336832", None, """
OBF|Freinage excessif (surtension DC)|OV|Allonger la décélération ou activer brA si l'application le permet.
""", partial=True)
add("Schneider Electric", "Altivar 630 / 930", "FAQ Schneider (extrait)", "https://www.se.com/us/en/faqs/FA369087", None, """
OCF|Surintensité|OC|Revoir les données de la plaque moteur.
""", partial=True)

add("Omron", "MX2 (3G3MX2-V2)", "MX2 Series Type V2 User's Manual I666-E1", "https://files.omron.eu/downloads/latest/manual/en/i666_mx2-ev2_users_manual_en.pdf", "omronmx2", span={"E43": "E45", "E50": "E59", "E60": "E68"}, text="""
E01|Surintensité à vitesse constante|OC
E02|Surintensité en décélération|OC
E03|Surintensité en accélération|OC|Vérifier aussi que le boost de couple n'est pas trop élevé.
E04|Surintensité (autres cas)|OC|Puissance du freinage par injection DC peut-être trop élevée.
E05|Protection de surcharge|OLM|Revoir le niveau thermique b012 / b212.
E06|Surcharge de la résistance de freinage|BRK|Taux d'utilisation limité par b090.
E07|Surtension|OV|Seuil d'environ 400 VDC en classe 200 V et 800 VDC en classe 400 V.
E08|Erreur EEPROM|MEM|Couper l'alimentation pour réarmer.
E09|Sous-tension|UV|Seuil d'environ 173 VDC en classe 200 V et 345 VDC en classe 400 V.
E10|Erreur du détecteur de courant|INT
E11|Erreur CPU|INT|Couper l'alimentation pour réarmer.
E12|Défaut externe|EXT|Entrée multifonction réglée sur 12 (EXT).
E13|Erreur USP : ordre de marche présent à la mise sous tension|CMD
E14|Défaut de terre|GF|Couper l'alimentation pour réarmer.
E15|Surtension de l'alimentation|OV|Tension d'entrée trop haute pendant 100 secondes : mesurer le réseau.
E19|Erreur du circuit de mesure de température|INT
E21|Température anormale du circuit de puissance|OH
E22|Erreur de communication du CPU|INT
E25|Erreur du circuit principal|INT
E26|Courant trop élevé sur l'entrée analogique FI|AI
E30|Erreur driver (IGBT)|SC|Couper l'alimentation pour réarmer.
E35|Erreur de thermistance|MOT
E36|Erreur du frein|MBR|Temps de contrôle du frein : b124.
E37|Arrêt de sécurité GS1 / GS2|STO|Revoir b145.
E38|Surcharge à basse vitesse|OLI|Vitesse de 0,2 Hz ou moins.
E40|Connexion de la console|KEY|Détection désactivée si b165 = 02.
E41|Erreur de communication Modbus|COM|Comportement réglé dans C076.
E43|Erreur DriveProgramming|PAR|E43 à E45 : erreur du programme. Voir le manuel DriveProgramming.
E50|Défaut utilisateur DriveProgramming|EXT|E50 à E59 : défaut déclenché par le programme de l'utilisateur.
E60|Erreur de la carte option|OPT|E60 à E68 : voir le manuel de la carte option.
E69|Délai de la carte option dépassé|OPT
E80|Codeur débranché|ENC|Revoir P077 et P015.
E81|Survitesse|OS|Revoir P026 et le nombre d'impulsions P011.
E83|Position hors plage|LIM|Revoir P072 et P073.
E99|Erreur d'autodiagnostic STO|STO
""")
add("Delta", "VFD-EL", "VFD-EL User Manual V1.02 (2008)", "https://static.chipdip.ru/lib/333/DOC032333140.pdf", None, """
oc|Surintensité|OC
ov|Surtension|OV
oH1|Surchauffe du radiateur|OH
Lv|Sous-tension|UV
oL|Surcharge du variateur|OLI|Admet 150 % du courant nominal pendant 60 secondes au maximum.
oL1|Surcharge électronique interne|OLM|Revoir Pr.07.00.
oL2|Surcharge moteur (surcouple)|OLM|Revoir Pr.06.03 à Pr.06.05.
HPF1|Erreur matérielle : limitation de courant (CC)|INT|Le manuel demande un retour usine.
HPF2|Erreur matérielle : surtension (OV)|INT|Le manuel demande un retour usine.
HPF3|Erreur matérielle : défaut de terre (GFF)|INT|Le manuel demande un retour usine.
HPF4|Erreur matérielle : surintensité (OC)|INT|Le manuel demande un retour usine.
bb|Base Block externe|INFO|Une entrée B.B a coupé la sortie. Désactiver l'entrée pour repartir. Voir Pr.08.07.
ocA|Surintensité en accélération|OC|Vérifier aussi le boost de couple Pr.07.02.
ocd|Surintensité en décélération|OC
ocn|Surintensité à vitesse constante|OC
EF|Défaut externe|EXT|Entrées MI3 à MI9.
cF1.0|EEPROM interne : écriture impossible|INT|Le manuel demande un retour usine.
cF1.1|EEPROM interne : écriture impossible|INT|Le manuel demande un retour usine.
cF2.0|EEPROM interne : lecture impossible|MEM
cF2.1|EEPROM interne : lecture impossible|MEM
cF3.0|Erreur phase U|INT|Le manuel demande un retour usine.
cF3.1|Erreur phase V|INT|Le manuel demande un retour usine.
cF3.2|Erreur phase W|INT|Le manuel demande un retour usine.
cF3.3|Erreur OV ou LV|INT|Le manuel demande un retour usine.
cF3.4|Erreur du capteur de température|INT|Le manuel demande un retour usine.
GFF|Défaut de terre|GF|Module IGBT peut-être endommagé.
cFA|Échec de l'accélération / décélération automatique|LIM|Énergie renvoyée trop forte ou variation brusque de la charge.
cE--|Erreur de communication RS485|COM|Voir le groupe de paramètres 9.
codE|Échec de la protection logicielle|INT|Le manuel demande un retour usine.
AErr|Erreur du signal analogique|AI|Vérifier le câblage de ACI.
FbE|Erreur du signal de retour PID|PID|Revoir Pr.10.01 et Pr.10.08.
PHL|Perte de phase|IPH
""", seen="image")
