"""French names for codes whose manual gives an English text. The English text is kept as `affiche`: it is what the display shows."""
TEXT = """
Error Over Voltage (1)|Surtension (1)
Error Under Voltage (2)|Sous-tension (2)
Error Over Current (4)|Surintensité (4)
Error Motor Overheat (9)|Surchauffe moteur (9)
Error Power Unit (12)|Défaut de l'unité de puissance (12)
Power Unit Not Ready (13)|Unité de puissance non prête (13)
Error Charge Relay (15)|Relais de précharge (15)
Error HSP5 Serial Com. (18)|Liaison série HSP5 (18)
Error Encoder 1 (32)|Défaut du codeur 1 (32)
Error Encoder Interface (35)|Défaut de l'interface codeur (35)
Main Contact Failure|Défaut du contacteur principal
Brake Switch Failure|Défaut du contact de frein
Speed Following Error|Écart de suivi de vitesse
Speed Selection Error|Erreur de sélection de vitesse
ETS Input Failure|Défaut de l'entrée ETS (ralentissement d'extrémité)
Analog Signal Failure|Défaut du signal analogique
Unintended Movement|Mouvement incontrôlé
ESD Input Failure|Défaut de l'entrée ESD (ralentissement d'urgence)
Direction Selection Failure|Erreur de sélection du sens
Drive Enable Switched Off|Validation du variateur coupée en marche
Serial Command Speed Error|Erreur de consigne de vitesse par liaison série
Rotor Learn Deviation|Apprentissage du rotor : écart
Rotor Learn COM|Apprentissage du rotor : communication
Overvoltage|Surtension
Undervoltage|Sous-tension
Ground fault|Défaut de terre
Overcurrent|Surintensité
Heatsink OT|Surchauffe du radiateur
Intake air OT|Air d'entrée trop chaud
Motor OT|Surchauffe moteur
Drive overload|Surcharge du variateur
Motor overload|Surcharge moteur
Bres overload|Surcharge de la résistance de freinage
Phase loss|Perte de phase
Opt Bus fault|Défaut de la carte bus optionnelle
Opt 1 IO fault|Défaut de la carte option E/S 1
Opt 2 IO fault|Défaut de la carte option E/S 2
Opt Enc fault|Défaut de la carte codeur optionnelle
External fault|Défaut externe
Speed fbk loss|Perte du retour de vitesse
Overspeed|Survitesse
Speed ref loss|Perte de la consigne de vitesse
Power down|Puissance non alimentée
OV safety|Surtension (sécurité)
Safety failure|Défaut du circuit de sécurité
Mot phase loss|Perte de phase moteur
Plc1 à Plc8 fault (33 à 40)|Défauts Plc1 à Plc8 de l'application (33 à 40)
Watchdog|Chien de garde
Trap error|Erreur système (trap)
System error|Erreur système
User error|Erreur utilisateur
Param error|Erreur de paramètre
Load default|Réglages d'usine chargés
Plc cfg error|Erreur de configuration Plc
DC overvoltage|Surtension du bus DC
Device overtemp|Surchauffe du variateur
Short circuit|Court-circuit
DC undervoltage|Sous-tension du bus DC
Earth fault|Défaut de terre
Fan fault|Défaut du ventilateur
BC short circuit|Court-circuit du hacheur de freinage
BC overheat|Surchauffe du hacheur de freinage
BR overheat|Surchauffe de la résistance de freinage
Cable cross con|Câbles réseau et moteur inversés
Supply phase|Perte de phase réseau
Motor phase|Perte de phase moteur
ID-run fault|Échec de l'identification du moteur
STO1 lost|Canal STO1 perdu
STO2 lost|Canal STO2 perdu
In choke temp|Surchauffe de la self d'entrée
External|Défaut externe
Safe torque off|Arrêt de sécurité STO
Brake start torque|Couple insuffisant à l'ouverture du frein
Brake not closed|Frein non fermé
Brake not open|Frein non ouvert
Option comm loss|Perte de communication avec l'option
Encoder 1|Codeur 1
Encoder 2|Codeur 2
Motor overtemp|Surchauffe moteur
Encoder cable|Câble du codeur
Forced trip|Déclenchement forcé
Speed feedback|Retour de vitesse
FPGA error 1|Erreur FPGA 1
FPGA error 2|Erreur FPGA 2
ADC error|Erreur du convertisseur ADC
JMU missing|Module mémoire JMU absent
Userset load|Chargement du jeu utilisateur
Brake slip (alarme)|Glissement du frein (alarme)
LVL time over (alarme)|Temps de mise à niveau dépassé (alarme)
Backup/Restore timeout|Délai de sauvegarde / restauration dépassé
Rating ID fault|Identification du calibre erronée
Earth leakage|Fuite à la terre
IGBT overload|Surcharge IGBT
Input phase loss|Perte de phase réseau
Wiring or earth fault|Erreur de câblage ou défaut de terre
DC link overvoltage|Surtension du bus DC
DC link undervoltage|Sous-tension du bus DC
Output phase loss|Perte de phase moteur
Control board temperature|Température de la carte de commande
IGBT overtemperature|Surchauffe IGBT
Cooling|Refroidissement insuffisant
IGBT temperature|Température IGBT
Excess temperature|Température excessive
Excess temperature difference|Écart de température excessif
External temperature|Température externe
External temperature 1|Température externe 1
External temperature 2|Température externe 2
CPTC-02 not found|Module CPTC-02 introuvable
Safe motor temperature|Température moteur (sécurité)
Fan|Ventilateur
Auxiliary fan broken|Ventilateur auxiliaire en panne
STO hardware failure|Défaut matériel STO
PU logic error|Erreur logique de l'unité de puissance
Rating ID mismatch|Calibre non concordant
Measurement circuit temperature|Circuit de mesure : température
SMT circuit malfunction|Défaut du circuit SMT
I/O communication loss|Perte de communication des E/S
Fan stuck|Ventilateur bloqué
PU communication|Communication avec l'unité de puissance
PU communication internal|Communication interne de l'unité de puissance
Power unit lost|Unité de puissance perdue
Measurement circuit ADC|Circuit de mesure : ADC
PU board powerfail|Alimentation de la carte de puissance
Measurement circuit DFF|Circuit de mesure : DFF
Charging feedback|Retour du circuit de précharge
Unknown PU fault|Défaut inconnu de l'unité de puissance
FPGA version incompatible|Version FPGA incompatible
Checksum mismatch|Somme de contrôle erronée
FBA A mapping file|Fichier de configuration du bus FBA A
Task overload|Surcharge du processeur (tâche)
Internal file load|Chargement d'un fichier interne
Internal record load|Chargement d'un enregistrement interne
Adaptive program|Programme adaptatif
Internal SSW fault|Défaut logiciel interne
User set fault|Défaut du jeu de paramètres utilisateur
Kernel overload|Surcharge du noyau logiciel
Parameter system|Système de paramètres
FBA A parameter conflict|Conflit de paramètres du bus FBA A
EFB comm loss|Perte de communication du bus intégré EFB
EFB config file|Fichier de configuration du bus intégré EFB
EFB invalid parameterization|Paramétrage du bus intégré EFB incorrect
EFB load fault|Chargement du bus intégré EFB
Control panel loss|Perte de la console
Panel loss|Perte de la console
I/O module comm loss|Perte de communication du module E/S
Option module comm loss|Perte de communication du module option
Incompatible option module|Module option incompatible
AI overvoltage|Tension trop élevée sur l'entrée analogique
Motor stall|Calage du moteur
Brake resistor|Résistance de freinage
Brake resistor wiring|Câblage de la résistance de freinage
BR excess temperature|Surchauffe de la résistance de freinage
BC IGBT excess temperature|Surchauffe IGBT du hacheur de freinage
Emergency ramp failed|Échec de la rampe d'urgence
FBA A communication|Communication du bus FBA A
ULC underload|Sous-charge (courbe ULC)
ULC overload|Surcharge (courbe ULC)
Signal supervision 1|Supervision de signal 1
External fault 1|Défaut externe 1
External fault 2|Défaut externe 2
External fault 3|Défaut externe 3
External fault 4|Défaut externe 4
External fault 5|Défaut externe 5
Running dry|Marche à sec
Safe torque off 1|Arrêt de sécurité STO, canal 1
Safe torque off 2|Arrêt de sécurité STO, canal 2
ID run|Identification du moteur
FB A force trip|Déclenchement forcé par le bus A
FB B force trip|Déclenchement forcé par le bus B
EFB force trip|Déclenchement forcé par le bus intégré EFB
Charge relay lost|Relais de précharge perdu
DC voltage difference|Écart de tension DC
Text file overflow|Fichier de textes trop grand
Text data overflow|Trop de données de texte
Mechanical brake closing failed|Échec de fermeture du frein mécanique
Mechanical brake opening failed|Échec d'ouverture du frein mécanique
Mechanical brake opening not allowed|Ouverture du frein mécanique non autorisée
Motor speed feedback|Retour de vitesse du moteur
Encoder internal|Défaut interne du codeur
Speed feedback configuration|Configuration du retour de vitesse
Load speed feedback|Retour de vitesse de la charge
10 Volts low|Tension 10 V trop faible
Live zero error|Signal analogique trop faible (zéro décalé)
DC link voltage low|Tension du bus DC basse
DC under voltage|Sous-tension du bus DC
Inverter overload|Surcharge du variateur
Motor overload temperature|Surcharge thermique du moteur
Motor thermistor overtemp|Surchauffe moteur (thermistance)
Torque limit|Limite de couple
Over current|Surintensité
Hardware mismatch|Matériel incompatible
Control word timeout|Délai du mot de commande dépassé
Temp. input error|Erreur de l'entrée température
Parameter error|Erreur de paramètre
Hoist mechanical brake|Frein mécanique de levage
Internal fan fault|Défaut du ventilateur interne
External fan fault|Défaut du ventilateur externe
Brake resistor short circuit|Court-circuit de la résistance de freinage
Brake resistor power limit|Limite de puissance de la résistance de freinage
Brake chopper fault|Défaut du hacheur de freinage
Brake check failed|Échec du contrôle de freinage
Heat sink temp|Température du radiateur
Motor phase U missing|Phase moteur U absente
Motor phase V missing|Phase moteur V absente
Motor phase W missing|Phase moteur W absente
Inrush fault|Trop de mises sous tension
Fieldbus communication fault|Défaut de communication du bus de terrain
Option fault|Défaut de la carte option
Mains failure|Coupure du réseau
Phase imbalance|Déséquilibre des phases
Internal fault|Défaut interne
Heat sink sensor|Sonde du radiateur
Overload of digital output 27|Surcharge de la sortie logique 27
Overload of digital output 29|Surcharge de la sortie logique 29
Ext. supply|Alimentation externe
Earth fault 2|Défaut de terre 2
Power card supply|Alimentation de la carte de puissance
24 V supply low|Alimentation 24 V trop faible
1.8 V supply low|Alimentation 1,8 V trop faible
Speed limit|Limite de vitesse
AMA calibration failed|AMA (adaptation moteur) : échec de l'étalonnage
AMA check Unom and Inom|AMA (adaptation moteur) : vérifier Unom et Inom
AMA low Inom|AMA (adaptation moteur) : Inom trop faible
AMA motor too big|AMA (adaptation moteur) : moteur trop gros
AMA motor too small|AMA (adaptation moteur) : moteur trop petit
AMA parameter out of range|AMA (adaptation moteur) : paramètre hors plage
AMA interrupted by user|AMA (adaptation moteur) : interrompue par l'utilisateur
AMA internal fault|AMA (adaptation moteur) : défaut interne
Current limit|Limite de courant
External interlock|Verrouillage externe
Feedback error|Erreur du retour de vitesse
Output frequency at maximum limit|Fréquence de sortie à la limite maximale
Mechanical brake low|Frein mécanique : courant d'ouverture trop faible
Voltage limit|Limite de tension
Control card over temperature|Surchauffe de la carte de commande
Heat sink temperature low|Température du radiateur trop basse
Option module configuration changed|Configuration des options modifiée
Safe Stop activated|Arrêt de sécurité activé
Power card temperature|Température de la carte de puissance
Illegal FC configuration|Configuration du variateur interdite
PTC 1 safe stop|Arrêt de sécurité PTC 1
Dangerous failure|Défaillance dangereuse
Safe Stop auto restart|Arrêt de sécurité : redémarrage automatique
Reduced power mode|Mode puissance réduite
Tracking error|Erreur de suivi
Illegal power section configuration|Configuration de la partie puissance interdite
Drive initialised to default|Variateur remis aux réglages d'usine
No safety option|Option de sécurité absente
Option detection|Détection des options
Mechanical brake sliding|Glissement du frein mécanique
Feedback monitor|Surveillance du codeur
Locked rotor|Rotor bloqué
Mixing fan fault|Défaut du ventilateur de brassage
New spare part|Nouvelle pièce de rechange
New typecode|Nouveau code de type
Timeout rampe|Temps de rampe dépassé
Desaturation IGBT|Désaturation IGBT
MultiUndervolt|Sous-tensions répétées
MultiOvercurr|Surintensités répétées
MultiDesat|Désaturations répétées
HeatsinkS OTUT|Température du radiateur hors limites
Phaseloss out|Perte de phase en sortie
Rope change|Câbles de traction à remplacer
IGBT overtemp|Surchauffe IGBT
BC wiring|Câblage du hacheur de freinage
Curr meas gain|Gain de la mesure de courant
Curr U2 meas|Mesure de courant U2
Curr V2 meas|Mesure de courant V2
Curr W2 meas|Mesure de courant W2
Autophasing|Calage du codeur (autophasing)
PS comm|Communication avec l'étage de puissance
NVMEMCORRUPTED|Mémoire non volatile corrompue
Fieldbus comm|Communication du bus de terrain
AI supervision|Supervision des entrées analogiques
Fieldbus par error|Erreur de paramètre du bus de terrain
Appl loading|Chargement de l'application
Application loading|Chargement de l'application
Calibration courant|Étalonnage de la mesure de courant
Calibration|Étalonnage de la mesure de courant
Stack overflow|Dépassement de pile logicielle
Macro parameterization|Paramétrage de la macro
Overfrequency|Fréquence trop élevée
STO diagnostics|Diagnostic STO
Cross connection|Câbles réseau et moteur inversés
Text 32-bit table|Table de textes 32 bits
Text 64-bit table|Table de textes 64 bits
Mot. rotat. unexp.|Rotation inattendue du moteur
Base Block (76)|Base Block : sortie coupée (76)
DeviceNet timeout|Délai DeviceNet dépassé
"""
N = dict(l.split("|") for l in TEXT.strip().splitlines())
