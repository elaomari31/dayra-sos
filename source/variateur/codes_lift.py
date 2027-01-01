"""Drives made for elevators. Lines: code|nom|family|note (note optional)."""
S = []
def add(brand, series, title, url, src, text, **k):
    S.append(dict(brand=brand, series=series, doc=title, url=url, src=src, text=text, lift=True, **k))

add("Yaskawa", "L1000V", "L1000V Quick Start Guide TOWP C710606 50B (TR)", "https://www.yaskawa.de/_downloads/download_d5260", "f11", """
bb|Blocage de sortie (Base Block)|INFO|مدخل رقمي أوقف خرج المغيّر. تحقق من وظائف المداخل ومن تتابع خزانة التحكم.
CF|Défaut de contrôle|LIM|بلغ حد العزم مدة طويلة أثناء التباطؤ. راجع الحمل وL7-01 إلى L7-04 وبيانات المحرك.
CPF02|Défaut circuit de commande (CPF02 à CPF24)|INT
CrST|Réarmement impossible|CMD|أُعطي أمر التصفير وأمر الصعود أو النزول ما زال فعالاً. أزل الأمر ثم صفّر.
dEv|Écart de vitesse|DEV|الإعدادان F1-10 وF1-11.
EF|Erreur commande montée/descente|CMD|أمرا الصعود والنزول جاءا معاً أكثر من 500 ms.
EF03|Défaut externe (EF03 à EF07, entrées S3 à S7)|EXT
FrL|Référence de vitesse absente|CMD|أمر الصعود أو النزول جاء قبل اختيار السرعة.
GF|Défaut de terre|GF|التسرب تجاوز 50% من التيار الاسمي.
Hbb|Safe Disable ouvert|STO|المدخل H1-HC مفتوح. تحقق من سلسلة الأمان.
HbbF|Safe Disable : un seul canal|STO
LF|Perte de phase de sortie|OPH
oC|Surintensité|OC|قد يحدث أيضاً إذا فتح كونتاكتور المحرك أثناء العمل.
oH|Surchauffe radiateur (alarme)|OH
oH1|Surchauffe radiateur|OH
oL1|Surcharge moteur|OLM
oL2|Surcharge variateur|OLI
ov|Surtension DC|OV
oS|Survitesse|OS|الإعدادات F1-08 وF1-09 وC5.
PF|Perte de phase d'entrée|IPH
PGo|Codeur déconnecté|ENC|تأكد أيضاً أن الفرامل تفتح قبل التسارع (F1-14).
rr|Transistor de freinage|BRK
SE1|Retour contacteur moteur|CON|لم تصل إشارة الكونتاكتور في الزمن S1-10.
SE2|Courant de démarrage insuffisant|CON|التيار عند الانطلاق أقل من 25% من تيار اللاحمل.
SE3|Courant de sortie insuffisant|CON|التيار أثناء الحركة أقل من 25% من تيار اللاحمل.
SE4|Retour frein|MBR
Uv1|Sous-tension DC|UV|الحد مضبوط في L2-05.
Uv2|Sous-tension alimentation de commande|PSU
Uv3|Circuit de précharge|CHG
oPE01|Capacité variateur incorrecte|PAR|صحّح o2-04.
oPE02|Paramètre hors plage|PAR
oPE03|Entrées multifonctions incompatibles|PAR|راجع H1-03 إلى H1-08.
oPE08|Fonction incompatible avec le mode de contrôle|PAR
oPE10|Courbe V/f incorrecte|PAR
Er-01|Auto-réglage : données moteur|TUN
Er-02|Auto-réglage : câblage|TUN
Er-03|Auto-réglage interrompu (STOP)|TUN
Er-04|Auto-réglage : résistance|TUN
Er-05|Auto-réglage : courant à vide|TUN
Er-08|Auto-réglage : glissement|TUN
Er-09|Auto-réglage : accélération|TUN|زد C1-01 وتحقق من L7-01 وL7-02.
Er-11|Auto-réglage : vitesse moteur|TUN
Er-12|Auto-réglage : détection courant|TUN|تأكد من إغلاق كونتاكتور المحرك أثناء العملية.
End1|Alerte réglage V/f|TUN
End2|Alerte saturation noyau|TUN
End3|Alerte courant nominal|TUN
End4|Erreur calcul glissement|TUN
End5|Erreur résistance|TUN
End6|Alerte inductance de fuite|TUN
End7|Alerte courant à vide|TUN
""")
add("Yaskawa", "L1000A", "L1000A Technical Manual Addendum TOEPC710616134G", "https://www.yaskawa.eu.com/_downloads/download_d18929", "f10", """
dEv|Écart de vitesse|DEV|الإعدادان F1-10 وF1-11. تأكد من فتح الفرامل.
dv3|Détection d'inversion|ENC|راجع E5-11 وF1-05 وترتيب أطوار المحرك.
TCF|TDCC : durée de vie câbles atteinte|ROPE
TCE|TDCC : erreur EEPROM|MEM
TCA|TDCC : alarme câbles|ROPE|يجب تبديل الحبال قريباً.
TCS|TDCC : à configurer|PAR
""", partial=True)
add("KEB", "COMBIVERT F5 Elevator", "F5 Elevator Reference Manual v3.34", "https://www.kebamerica.com/wp-content/uploads/2023/08/00F5LUB-K334-Combivert-F5-Reference-v3.34.pdf", "kebf5", """
EOP|Error Over Voltage (1)|OV|الحد 840VDC لمغيّر 460V و400VDC لمغيّر 230V. افحص مقاومة الفرملة وترانزستورها.
EUP|Error Under Voltage (2)|UV|الحد 240VDC لمغيّر 460V و216VDC لمغيّر 230V.
EOC|Error Over Current (4)|OC|إذا ظهر عند كل انطلاق: تسرب أرضي أو كونتاكتور محرك تالف أو ترانزستور فيه قصر.
EOHI|Surchauffe interne (6)|OH
EnOHI|Surchauffe interne terminée (7)|INFO
EOH|Surchauffe module de puissance (8)|OH
EOL|Surcharge (16)|OLI|تأكد من فتح الفرامل ومن بيانات المحرك والإنكودر.
EnOH|Surchauffe module terminée (36)|INFO
EdOH|Error Motor Overheat (9)|MOT|المجس على T1 وT2.
nEdOH|Moteur refroidi, réarmement possible (11)|INFO
EPU|Error Power Unit (12)|INT|يحتاج فحصاً وإصلاحاً من الصانع.
no_PU|Power Unit Not Ready (13)|INT|تحقق من الكابل الشريطي بين بطاقة التحكم والقدرة.
ELSF|Error Charge Relay (15)|CHG
nEOL|Surcharge terminée (17)|INFO|يمكن التصفير الآن.
EBus|Error HSP5 Serial Com. (18)|KEY|تحقق من تركيب لوحة العرض وموصل X6C.
EOL2|Surcharge basse vitesse (19)|OLI|راجع بيانات المحرك والإنكودر LE02 وLE03 وLE06.
nEOL2|Surcharge basse vitesse terminée (20)|INFO
EOH2|Protection électronique moteur (30)|OLM|راجع LM08 وLM09 وLM11.
EEF|Défaut externe (31)|EXT
EEnC1|Error Encoder 1 (32)|ENC
EENCC|Error Encoder Interface (35)|ENC|راجع LE12 لمعرفة التفاصيل.
EPuci|Unité de puissance invalide (49)|INT
EPuch|Unité de puissance changée (50)|INFO|تزول تلقائياً.
EHyb|Carte codeur invalide (52)|ENC|تحقق من بطاقة الإنكودر ودبابيسها.
Ebr|Courant moteur faible (56)|CON|افحص كونتاكتور المحرك وأسلاك المحرك وملفاته.
EInI|Initialisation MFC (57)|INT|بدّل بطاقة التحكم.
EOS|Survitesse (58)|OS|الحد 110%. راجع LN01 إلى LN03.
EHybC|Carte codeur changée (59)|INFO|إن لم تختف فأعد إدخال LE01.
ECdd|Calcul données moteur (60)|TUN|راجع LM01 إلى LM07 وإغلاق كونتاكتور المحرك.
bbL|Base Block (76)|INFO|نُزع أمر التمكين I7 والتيار ما زال خارجاً.
150|Main Contact Failure|CON
151|Brake Switch Failure|MBR
152|Speed Following Error|DEV|راجع LX14 وحد العزم.
153|Speed Selection Error|CMD
154|ETS Input Failure|CMD|مدخل التباطؤ الطرفي الاضطراري غائب.
157|Analog Signal Failure|CMD|أمر السرعة التماثلي غائب عند الانطلاق.
158|Unintended Movement|MBR|حركة غير مقصودة بعد التوقف: أوقف المصعد حتى تفحص الفرامل.
160|ESD Input Failure|CMD|مدخل التباطؤ الاضطراري غائب.
161|Direction Selection Failure|CMD|الصعود I5 والنزول I6 جاءا معاً.
162|Drive Enable Switched Off|CMD|نُزع I7 أثناء الحركة. تحقق من سلسلة الأمان وأقفال الأبواب.
166|Serial Command Speed Error|CMD
168|Rotor Learn Deviation|ENC
169|Rotor Learn COM|ENC
""")
add("Gefran / WEG", "ADL300", "ADL300 Fast installation and commissioning 1S9FNEN", "https://static.weg.net/medias/downloadcenter/h11/hb9/WEG-ADL300-Fast-installations-commissioning-1S9FNEN-en.pdf", "adl300", """
1 OV|Overvoltage|OV
2 UV|Undervoltage|UV
3 GNDF|Ground fault|GF
4 OC|Overcurrent|OC|راجع القائمة 17 (منظم التيار).
5 DES|Desaturation IGBT|SC|افحص أيضاً عزل مقاومة الفرملة.
6 MUV|MultiUndervolt|UV|تكرر انخفاض الجهد أكثر من العدد المسموح.
7 MOC|MultiOvercurr|OC|تكرر زيادة التيار خلال 30 ثانية.
8 MDES|MultiDesat|SC
9 HOT|Heatsink OT|OH
10 HSOT|HeatsinkS OTUT|OH|حرارة IGBT مرتفعة أو منخفضة جداً.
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
21 EF|External fault|EXT|المدخل المبرمج لا يصله 24V.
22 SFL|Speed fbk loss|ENC
23 OS|Overspeed|OS
24 SRL|Speed ref loss|DEV|الفرق أكثر من 100 rpm.
26 PRR|Power down|UV|أُعطي أمر التمكين وجهة القدرة بدون تغذية.
27 PHLO|Phaseloss out|OPH
28 OVSF|OV safety|STO
29 SF|Safety failure|STO
30 MOTL|Mot phase loss|OPH
31 ROPC|Rope change|ROPE
33 PLC1|Plc1 à Plc8 fault (33 à 40)|PAR|المعنى يتعلق بتطبيق المصعد؛ راجع دليل Lift Alarms.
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
ENC1D|Codeur sens inverse|ENC|اعكس إشارتي A وB أو غيّر اتجاه الإنكودر في الإعدادات.
ENC1Z|Impulsion Z absente|ENC
ENC1U|Signal U du codeur absent|ENC
OT|Surchauffe moteur|MOT
BAE|Retour frein|MBR
CONE|Retour contacteur|CON
""")
add("Fuji Electric", "FRENIC-Lift LM3", "FRENIC-Lift (LM3) common specifications", "https://www.fujielectric.com/products/drives_inverters/ac_drives_lv/product_series/frenic-liftlm3_common.html", "fujilm3", """
0C1|Surintensité en accélération|OC|قد يظهر أيضاً عند قصر أو تسرب أرضي في الخرج.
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
Er6|Erreur d'opération|MBR|إشارة الفرامل BRKE لا توافق BRKS، أو سرعتان متطابقتان في L11 إلى L18.
Er7|Auto-réglage|TUN
Er8|Communication RS485|COM
ErF|Sauvegarde en sous-tension|MEM
ErH|Matériel interne|INT
ECF|Circuit STO (EN1, EN2)|STO
P9|Rupture câble codeur (PG)|ENC|يظهر على الشاشة قريباً من Pg.
ErE|Écart de vitesse|DEV
PbF|Circuit de charge|CHG
OT|Surcouple|LIM|الإعدادان E34 وE35.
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
bF-Err|Surveillance ouverture frein (46)|MBR|الزمن مضبوط في P5-05.
bF-Loc|Frein : blocage (47)|MBR|تجاوز عدد محاولات P5-06. التصفير لتقني مؤهل فقط.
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
Ed-Pd|Câble codeur trop long (30.71)|ENC|الحد 100 متر.
Enc-CF8|Type de codeur non choisi (111)|PAR|راجع P6-04 وP6-05.
Enc-CL|Module codeur absent (32)|OPT
Enc-Er|Retour codeur (30)|ENC
Enc-PP|Nombre d'impulsions à 0 (99)|PAR|أدخل عدد النبضات في P6-03.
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
Odr-Er|Ordre de marche incorrect (55)|CMD|يجب أن يصل STO والاتجاه قبل أمر السرعة.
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
O-Volt|Surtension DC (06)|OV|تحقق أيضاً من توازن الكابينة مع الثقل المعاكس.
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
Sto-F|Circuit STO (29)|STO|الجهد على STO1 وSTO2 يجب أن يكون أكبر من 18V والفرق بينهما أقل من 100 ms.
Sto-L|STO ouvert en marche (101)|STO
Sto-S|État STO (39)|STO|راجع P11-24.
th-FLt|Thermistance radiateur (16)|INT
UPS-L|Surcharge UPS (110)|OLI|في وضع الإنقاذ؛ راجع P7-04.
U-t|Sous-température (09)|UT
U-Volt|Sous-tension DC (07)|UV|عادي إذا ظهر عند قطع الكهرباء فقط.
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
0014|Cable cross con|GF|أسلاك الدخل وكابل المحرك معكوسان، أو تسرب أرضي.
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
0210|JMU missing|MEM|تأكد من تركيب وحدة الذاكرة JMU.
0309|Appl loading|INT
0310|Userset load|PAR
2405|Brake slip (alarme)|MBR|الفرامل تنزلق: أوقف المصعد وافحص الفرامل.
2406|LVL time over (alarme)|CMD
""")

# The display shows Turkish text and no number. The printed manual hyphenates "Topraklama Ko-ruma".
add("Hedefsan", "HD Driver", "HD Driver User Manual (TR/EN)", "https://hedefsan.net/assets/dokumanlar/HD-Driver-User-Manual-EN.pdf", "HD-Driver-User-Manual-EN.pdf", """
Aşırı Akım|Surintensité (OverCurrent)|OC|قد يكون السبب أيضاً نقص طور في الخرج أو إنكودر تالف.
Akım Sensörü|Capteur de courant (Current Sensor)|INT
Yüksek Isı|Surchauffe variateur (High Temperature)|OH
Frenleme Ünitesi|Unité de freinage (BrakeUnit)|BRK
Yüksek Tork|Couple trop élevé (HighTorque)|OLM|محرك محجوز أو جهد دخل ضعيف أو إنكودر أو طور خرج مرتخٍ.
Hız Sapması|Écart de vitesse (SpeedDeflection)|DEV|زمن التسارع قصير أو الحمل ثقيل أو تيار اللاحمل منخفض في الإعدادات.
Yüksek DC Bara|Surtension bus DC (High DC Bara)|OV
Düşük DC Bara|Sous-tension bus DC (Low DC Bara)|UV
Motor Yok|Moteur absent (No Motor)|OPH|أو أن قدرة المحرك أقل من 1/20 من قدرة المغيّر.
D.Hız Yüksek Akım|Surintensité à basse vitesse|OC|راجع جهد الشبكة وبيانات المحرك وزمن التباطؤ.
Enkoder Hatası|Défaut codeur (Encoder Error)|ENC
Dururken A.Akım|Courant présent à l'arrêt (Stationary Over-Current)|CMD|مع محرك متزامن: خفّض زمن إنزال التيار عند التوقف.
Çalışır.Ters Yön|Rotation inverse pendant la marche|ENC|ترتيب أطوار الإنكودر لا يوافق المحرك، أو حد التيار منخفض.
Dururken Hız Ters|Vitesse détectée à l'arrêt|MBR|الفرامل مرتخية والكابينة تنزلق: أوقف المصعد وافحص الفرامل.
Yanlış.Mot.Fazı|Ordre des phases moteur incorrect (Wrong Motor Phase)|PAR|صحّح توصيل كابل المحرك أو الإعدادات.
Aynı Yön. Aşırı Hız|Survitesse, même sens|OS|أعد التعرف الآلي (auto-apprentissage) إن كان المحرك متزامناً.
T.Yönde A.Hız|Survitesse, sens inverse|OS|أعد التعرف الآلي (auto-apprentissage) إن كان المحرك متزامناً.
Motor Yönü Ters|Sens moteur inversé (Motor Direction Reverse)|ENC
Enkoder Hab. Hata|Communication codeur|ENC|أعد التعرف الآلي للإنكودر بعد فحص الأسلاك.
Motor Kısa Devre|Court-circuit moteur (Motor Short Circuit)|SC
RST Yüks.Voltaj|Tension réseau trop élevée (RST High Voltage)|OV
Enkoder Yok|Codeur absent (No Encoder)|ENC
Hatali Enkoder|Codeur : angle non appris (Faulty Encoder)|TUN|قم بالتعرف الآلي للإنكودر.
Motor Asırı Akım|Surcharge / surintensité moteur (Motor Over Current)|OLM
SinCos Enk.Hata|Codeur SinCos|ENC
Giriş Faz Kaybı|Perte de phase d'entrée (Input Phase Missing)|IPH
Aşırı Hız Koruma|Protection survitesse (OverSpeed Protection)|OS
Yüksek H.A.Akım|Surintensité à haute vitesse|OC|راجع جهد الشبكة وبيانات المحرك والإنكودر.
Topraklama Koruma|Défaut de terre (Ground Protection)|GF
Dengesiz Çıkış|Sortie déséquilibrée (Unbalance Out)|OPH
Akım Sensörü Arız|Capteur de courant défectueux (Current Sensor Broken)|INT
FrenDirencKDevre|Court-circuit résistance de freinage|BRK
Anlık Aşırı Akım|Surintensité instantanée à l'arrêt (Sudden Over Current)|INT|تيار عالٍ في الخرج والمغيّر متوقف: الدليل يطلب فحصاً من مختص.
Giriş Faz Hatası|Chute de tension d'entrée en marche (Input Phase Error)|CHG|التغذية ضعيفة أو ريليه الشحن تالف.
""", probe={"Topraklama Koruma": "Topraklama Ko-"})

add("LCM", "iLift (inverter)", "iLift Inverter Hata Kodları (TR)", "https://www.lcmlift.com/upload/dsy_Ilift.Inverter.Hata.Kodlari_1590731793.pdf", "lcm", """
1|Communication (console / clavier)|KEY|كابل لوحة العرض قد يكون مفصولاً. أطفئ المغيّر ثم شغّله.
2|Communication (console / clavier)|KEY|كابل لوحة العرض قد يكون مفصولاً. أطفئ المغيّر ثم شغّله.
3|Communication (console / clavier)|KEY|كابل لوحة العرض قد يكون مفصولاً. أطفئ المغيّر ثم شغّله.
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
34|Vitesse non nulle à l'arrêt|MBR|تحقق من الفرامل أولاً.
35|Ordre des phases moteur incorrect|PAR|صحّح توصيل كابل المحرك أو الإعدادات.
36|Survitesse, même sens|OS
37|Survitesse, sens inverse|OS
38|Ordre des phases du codeur UVW|ENC
39|Communication codeur|ENC
40|Surintensité abc (instantanée)|OC|قد يكون طور من المحرك متصلاً بالأرض.
41|Détection du frein|MBR
42|Surtension d'entrée|OV
43|Fil du codeur UVW coupé|ENC
44|Attente (Standby)|INFO
45|Codeur : auto-apprentissage non fait|TUN|قم بالتعرف الآلي للإنكودر.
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
63|Chute de tension pendant la marche|CHG|التغذية ضعيفة أو ريليه الشحن تالف.
64|Surintensité|OC|الدليل يحيل على خطوات الأعطال 40 إلى 46.
65|Surintensité|OC|الدليل يحيل على خطوات الأعطال 40 إلى 46.
""")

add("STEP", "iAStar-S3", "iAStar-S3 Teknik Dökümanı (TR)", "https://www.mrlift.com.tr/iAStar-S3.pdf", "mr_iAStar-S3", """
1|Module de puissance|SC|قصر في الخرج أو تغذية الوحدة أو حرارة المحيط.
2|Défaut DSP|INT
3|Surchauffe radiateur|OH
4|Unité ou résistance de freinage|BRK
5|Fusible fondu|INT
6|Couple trop élevé|OLM
7|Écart de vitesse|DEV
8|Surtension|OV
9|Sous-tension|UV
10|Perte de phase de sortie|OPH|يظهر أيضاً إذا كانت قدرة المحرك أقل من 1/20 من قدرة المغيّر.
11|Surintensité / surcharge moteur|OLM|تيار المحرك تجاوز 150% لمدة دقيقة.
12|Défaut codeur (pas de retour)|ENC
13|Courant détecté à l'arrêt|CMD
14|Vitesse inverse pendant la marche|ENC|ترتيب أطوار المحرك لا يوافق الإنكودر.
15|Vitesse détectée sans ordre de marche|MBR|الفرامل مرتخية والمصعد ينزلق، أو اهتزاز في الإنكودر.
""")

# The guide prints "OC n" / "OU n" with n = 1 acceleration, 2 deceleration, 3 constant speed.
add("Fuji Electric", "FRENIC-Lift (guide 2006)", "FRENIC-Lift Hızlı Devreye Alma Kılavuzu 04/09/06 (TR)", "https://www.mrlift.com.tr/frenic_lift_starting_guide_tr.pdf", "mr_frenic_lift_starting_guide_tr", """
OC1|Surintensité en accélération|OC|قد يكون السبب أن الفرامل لم تفتح، أو انقطاع سلسلة الأمان أو قفل باب أثناء الحركة.
OC2|Surintensité en décélération|OC|قد يكون السبب أن الفرامل لم تفتح، أو انقطاع سلسلة الأمان أو قفل باب أثناء الحركة.
OC3|Surintensité à vitesse constante|OC|قد يكون السبب أن الفرامل لم تفتح، أو انقطاع سلسلة الأمان أو قفل باب أثناء الحركة.
OU1|Surtension en accélération|OV|تحقق أيضاً من ثقل الموازنة.
OU2|Surtension en décélération|OV|تحقق أيضاً من ثقل الموازنة.
OU3|Surtension à vitesse constante|OV|تحقق أيضاً من ثقل الموازنة.
LU|Sous-tension|UV
Lin|Perte de phase d'entrée|IPH
OH1|Surchauffe radiateur|OH
OH2|Alarme externe (THR)|EXT
OH3|Surchauffe interne|OH
OH4|Surchauffe moteur (PTC)|MOT|الإعداد H26.
PG|Défaut codeur|ENC|قد تكون الفرامل مغلقة أو المحرك محجوزاً.
ErE|Écart de vitesse|DEV|الإعدادات L90 وL91 وL92 ودقة الإنكودر L02.
OL1|Surcharge moteur 1|OLM|الإعدادات F10 إلى F12.
OLU|Surcharge variateur|OLI|الإعدادان F09 وF26.
Er1|Mémoire|MEM
Er2|Communication console|KEY
Er3|CPU|INT
Er4|Communication carte option|OPT
Er5|Carte option|OPT
Er6|Erreur d'opération|MBR|راجع سرعات L11 إلى L18، وإشارة الفرامل BRKE والزمن L84.
Er7|Auto-réglage|TUN
Er8|Communication RS485|COM
OS|Survitesse|OS|السرعة تجاوزت 1.2 مرة F03. راجع P01 وL02.
""", probe={**{f"OC{n}": "OC n" for n in (1, 2, 3)}, **{f"OU{n}": "OU n" for n in (1, 2, 3)}})
