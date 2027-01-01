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
16|Mouvement involontaire|UCM|بعد إصلاح السبب: اضغط EXIT مدة 60 ثانية لإزالة العطل.
17|Frein moteur|MBR|بعد إصلاح السبب: اضغط EXIT مدة 60 ثانية لإزالة العطل.
18|Mouvement en sens inverse|CMD|بعد إصلاح السبب: اضغط EXIT مدة 60 ثانية لإزالة العطل.
19|Mettre en position correcte (817 / 818)|LIMSW
20|Pas d'impulsions codeur|ENC
21|Court-circuit ML|MAG|بعد إصلاح السبب: اضغط EXIT مدة 60 ثانية لإزالة العطل.
""")

add("Hedefsan", "HD-BE (erreurs permanentes)", "HD-BE User Guide", "https://hedefsan.net/assets/dokumanlar/HD-BE-User-Guide-EN.pdf", "HD-BE-User-Guide-EN.pdf", """
1|Mouvement involontaire (Inverse movement)|UCM|أصلح السبب أولاً ثم اضغط ESC باستمرار حتى يختفي العطل.
2|Mouvement en sens inverse|CMD|أصلح السبب أولاً ثم اضغط ESC باستمرار حتى يختفي العطل.
3|Court-circuit ML|MAG|أصلح السبب أولاً ثم اضغط ESC باستمرار حتى يختفي العطل.
4|Pontage (Bridging error)|BRIDGE|أصلح السبب أولاً ثم اضغط ESC باستمرار حتى يختفي العطل.
5|Contact du limiteur de vitesse (Reg. switch)|GOV|أصلح السبب أولاً ثم اضغط ESC باستمرار حتى يختفي العطل.
6|Court-circuit serrure|BRIDGE|أصلح السبب أولاً ثم اضغط ESC باستمرار حتى يختفي العطل.
7|Surveillance du frein moteur|MBR|أصلح السبب أولاً ثم اضغط ESC باستمرار حتى يختفي العطل.
8|Survitesse|OS|أصلح السبب أولاً ثم اضغط ESC باستمرار حتى يختفي العطل.
9|Retour contacteurs KRC|CON|أصلح السبب أولاً ثم اضغط ESC باستمرار حتى يختفي العطل.
""", partial=True)

# The manual is a scan without text: read by eye from pages 19-22 of the printed numbering.
add("Konel", "Revo-LC", "Revo-LC 81/20 Asansör Kumanda Kartı Kullanım Kılavuzu (2019)", "https://www.mrlift.com.tr/1567066761.pdf", None, """
01|Communication cabine (CAN1)|LCOM|تأكد من مرور GND على جانبي CANH وCANL في الكابل المرن.
02|Communication paliers (CAN2)|LCOM|تأكد من وجود مقاومة نهاية الخط.
03|Porte ne se ferme pas|DCLOSE|الإعداد B05 (زمن انتظار القفل). افحص ريليهات الغلق A3-B3 في بطاقة الكابينة.
04|Porte ne s'ouvre pas|DOPEN|افحص ريليهات الفتح A5-B5 في بطاقة الكابينة.
05|Hors zone de travail|MAG|افحص إشارة الإنكودر ومكان مغناطيسات الطوابق.
06|Temps grande vitesse dépassé|TRAVEL|الإعداد B06.
07|ML1/ML2 absent à l'approche|MAG|راجع منحنيات التباطؤ I02 وI03 وI04 وأعد تعريف البئر.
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
18|Contact UCM, machine sans réducteur|MBR|البطاقة تراقب ميكروسويتش الفرامل.
19|Contact UCM, machine à réducteur|GOV|البطاقة تراقب كونتاكت بوبينة محدد السرعة.
20|Sécurité porte cabine et palière absente|DCLOSE|إن لم يوجد قاطع نهاية للباب فراجع C06.
21|Pontage de porte : porte non ouverte|BRIDGE
22|Pontage de porte détecté|BRIDGE
23|Limite haute 818 coupée|LIMSW
24|Limite basse 817 coupée|LIMSW
25|Défaut variateur (entrée DFI)|VFDF
26|PTC moteur|MOT
27|Dépassement de temps programme|PAR|راجع إعدادات الأزمنة.
28|Secours UPS non terminé|RESC|الإعداد H03.
29|817 et 818 coupés ensemble|LIMSW
30|Mise à niveau non terminée|TRAVEL|الإعداد B32.
31|ML1/ML2 absent en zone de porte|MAG|راجع منحنيات التباطؤ I02 وI03 وI04.
32|Surcharge cabine (entrée 804)|OVLOAD
33|Charge maximale|OVLOAD
34|Destination perdue|CPU|الدليل يطلب الاتصال بالمورّد.
35|ML1/ML2 absent au départ|MAG
36|Compteur M0|MAG
37|Communication duplex (CAN3)|LCOM
38|Pas de mouvement|TRAVEL|افحص مخارج السرعة والاتجاه وإعدادات المغيّر.
39|Alimentation 24V sous 19V|V24
40|Temps petite vitesse dépassé|TRAVEL|الإعداد B07.
41|Ordre des phases RST|PHSEQ
42|Phase RST manquante|PHNET
43|135 coupé en marche|DLOCK
44|140 coupé en marche|DLOCK
49|Étage non trouvé en montée|MAG|افحص أيضاً 817 و818.
""", seen="image")

add("Arkel", "ARCODE", "Arcode Hızlı Kurulum Kılavuzu V2.13 (TR)", "https://orpanelektrik.com.tr/tema/genel/uploads/urunler/katalog/Arcode-H%C4%B1zl%C4%B1-Kurulum-K%C4%B1lavuzu.V213.tr.pdf", "arcode", """
01|Lecture des paramètres impossible|MEM
02|Écriture des paramètres impossible|MEM
03|Paramètres plus récents que le logiciel|PAR
04|Communication carte ENCA|ENC|افحص الكابل المسطح بين ENCA وArcode وLED البطاقة ونوع الإنكودر.
05|Configuration DIP switch|CPU|الدليل يطلب الاتصال بـ ARKEL.
06|Canal codeur non connecté|ENC
07|Courant au-dessus de la limite du variateur|OC
08|Courant longtemps proche de la limite du variateur|OLI|تحقق من التوازن ومن فتح الفرامل.
10|Contacteurs principaux : chute non détectée|CON|يجب أن يكون مدخل KRC فعالاً عندما تسقط الكونتاكتورات.
11|Contacteurs principaux : collage non détecté|CON|إن وصل 140 ولم يصل 140P فافحص بطاقة شنط الأبواب.
12|Frein : fermeture non détectée|MBR|يجب أن تصل إشارة 100 إلى BRC والفرامل مغلقة.
13|Frein : ouverture non détectée|MBR
14|Surtension bus DC|OV|جهد الشبكة يجب ألا يتجاوز 420V. افحص مقاومة الفرملة.
15|Sous-tension bus DC|UV|جهد الشبكة يجب ألا ينزل تحت 340V.
16|Défaut module de puissance (IPM)|SC|في الصيانة: أوقف المصعد بضغط الزرين معاً. في الخدمة العادية افحص مقاومة الفرملة وسلسلة الأمان.
17|Mesure de vitesse codeur incohérente|ENC
18|Survitesse cabine|OS
19|Vitesse de référence non atteinte|DEV
20|Communication avec le codeur impossible|ENC
21|Phase réseau absente|PHNET
22|Ordre des phases incorrect|PHSEQ
23|Alimentation 24V faible|V24|أقل من 20VDC.
24|Cabine au-dessus du dernier étage|MAG
25|Cabine sous le premier étage|MAG
26|Somme des courants non nulle|GF
27|Temps de course maximal dépassé|TRAVEL
28|Signal EN absent|CON|يجب أن تصل إشارة 100 إلى EN عند غلق الكونتاكتورات. راجع إعداد بطاقة شنط الأبواب.
29|Court-circuit ML1-ML2|MAG|عطل دائم.
30|Ordre ML1-ML2 incorrect ou illisible|MAG|ML1 في الأسفل وML2 في الأعلى. عطل دائم.
31|Porte(s) non fermée(s)|DCLOSE
32|Porte(s) non ouverte(s)|DOPEN
33|Porte(s) non verrouillée(s)|DCLOSE|افحص 137 و140.
34|140 présent sans 130|BRIDGE|افحص توصيل سلسلة الأمان.
35|Chaîne de sécurité (120) coupée en marche|CHAIN
36|Codeur absolu (Elgo LIMAX)|ENC|انظر شاشة "Limax Durumu" في قائمة Info.
37|140 coupé en marche|DLOCK
38|Position codeur différente des aimants|ENC|الفرق أكبر من 15 سم: مغناطيس تحرك أو انزلاق في الحبال أو في وصلة الإنكودر.
39|Aimant d'étage non vu|MAG
40|Signal séisme|EMERG|عطل دائم.
41|817 n'a pas été coupé|LIMSW|عطل دائم.
42|817 n'est pas revenu|LIMSW
43|818 n'a pas été coupé|LIMSW|عطل دائم.
44|818 n'est pas revenu|LIMSW
45|Fin de course de porte|DCLOSE|راجع P0013 وP0020.
47|Résistance de freinage trop chaude|BRK|تأكد من قيمة المقاومة وتهويتها.
48|Radiateur trop chaud|OH|الإعداد P0774.
49|Défaut externe XER1 (arrêt immédiat)|EXT
50|Défaut externe XER2 (arrêt à l'étage)|EXT
51|Blocage externe XBL1 (arrêt immédiat)|EXT
52|Blocage externe XBL2 (arrêt à l'étage)|EXT
53|Sens codeur inversé|ENC|غيّر اتجاه الإنكودر من القائمة؛ مع محرك بدون ريدكتور أعد الضبط الآلي.
54|Erreur OGD (maintien au départ)|PAR|خفّض كسب إمساك الإقلاع.
55|Contacteur tombé|CON
56|817 et 818 coupés ensemble|LIMSW
57|Courant moteur déséquilibré|OPH
58|Offset des capteurs de courant|INT
59|Cabine en sens inverse|LIMSW|تحقق أيضاً من اتجاه المحرك في وضع الصيانة.
60|Pontage de portes (carte DBR)|BRIDGE
61|Erreur CPU (UDI)|CPU
62|Erreur CPU (Overflow)|CPU
63|Erreur CPU (Watchdog)|CPU
65|Communication carte DFC|BRIDGE|P1029. افحص توصيل البطاقة وتحديثها.
66|Contacts de porte ou carte DFC|BRIDGE
71|Clé de licence (dongle) absente|PAR|P0839.
72|Fonction limitée par la licence|PAR|P0839.
73|Accès gaine détecté|PIT|عطل دائم.
74|Angle d'offset codeur introuvable|ENC|نوع الإنكودر خاطئ على الأرجح.
75|Retour verrou cabine (CML)|GOV|عطل دائم.
76|Clé de réarmement gaine active|PIT
79|Courant au-dessus de la limite moteur|OC
80|Courant longtemps proche de la limite moteur|OLM|P0159 وP0429.
81|Identité de groupe en double|LCOM|P0086.
82|Nombre d'étages différent dans le groupe|PAR|P0002.
83|Verrou APRE non ouvert|GOV|P0788. عطل دائم.
84|Verrou APRE non fermé|GOV|P0788 وP0804. عطل دائم.
85|Référence codeur|ENC|P0868. عجلة الإنكودر قد تنزلق.
86|UCM détecté|UCM|عطل دائم.
87|Sortie de la zone de mise à niveau|UCM|P0075. عطل دائم.
88|Survitesse pendant la mise à niveau|OS|P0814.
89|Cabine non tenue au départ|DEV|اضبط KP وKD لإمساك الإقلاع.
90|Survitesse pendant la pré-ouverture|OS|P0813.
91|Gaine trop longue (apprentissage)|WELL
92|Suivi de position|ENC|P1085.
93|Date d'entretien dépassée|SRV|P1005 وP1006.
94|Fusible éclairage cabine|EXT|لا توجد 220V في بطاقة الكابينة IBC-S.
95|Clé de dégagement manuel (MEM / SEV)|INFO|مفتاح الإنقاذ اليدوي مفعّل والكهرباء موجودة: أرجعه إلى وضعه العادي.
96|Test UPS échoué|RESC|عطل دائم.
97|Limite d'inversions de sens atteinte|ROPE|P0964. عطل دائم.
98|Périphérique critique hors service|LCOM
99|Correction du glissement des câbles|ROPE|حركة التصحيح تجاوزت 100 سم: افحص انزلاق الحبال على البكرة.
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
6|Temps entre étages dépassé|TRAVEL|في السرعة البطيئة: C09.
7|Porte ne s'ouvre pas|DOPEN|C04 للباب A وC34 للباب B.
8|Porte ne se ferme pas|DCLOSE|C03 للباب A وC33 للباب B.
9|817 et 818 absents|LIMSW
11|Erreur de compteur|MAG|رقم الطابق لا يوافق 817 / 818.
12|Sens codeur incorrect|ENC|بدّل ENA مع ENB.
13|Pas de signal codeur|ENC|C29.
14|Erreur bypass|BRIDGE|مدخل BTP فعال والمصعد في الوضع العادي: أرجع مفتاح bypass إلى وضعه.
15|Étage de parking incorrect|PAR|B04 يجب ألا يتجاوز A01-1.
16|Étage incendie incorrect|PAR|B05 يجب ألا يتجاوز A01-1.
18|Cabine ne répond pas|LCOM|A18. راقب LED BE وLE.
19|Communication paliers|LCOM|A19. راقب LED BE وLE.
20|PTC / thermistance absent|MOT
21|HU-HD absents|LIMSW|A11. قواطع السرعة العالية HU وHD.
22|Température moteur de porte|EXT|المدخل DTP.
23|Réinitialisation désactivée|INFO|B30.
24|Gaine non apprise|WELL
25|Données codeur incorrectes|WELL
26|Température local machine|MROOM|B43 هو الحد الأعلى.
27|Défaut variateur|VFDF|المدخل DER.
29|Contacteur collé|CON|المدخل CNT.
30|Modem GSM|COM
31|Ordre des phases|PHSEQ
32|Relais de phase externe (FKI)|PHNET
33|ML2 ouvert à l'étage|MAG
34|Court-circuit ML2|MAG
35|Phase L1/R absente|PHNET
36|Phase L2/S absente|PHNET
37|Phase L3/T absente|PHNET
39|Numéro de groupe|LCOM|A13.
40|Contacts de porte ouverts, porte fermée|DCLOSE|KL1 وKL2.
41|Temps de mise à niveau dépassé|TRAVEL|C16.
44|KL1 - KL2 absents en bypass|DCLOSE
45|Pontage carte SDB|BRIDGE
49|Secours : porte non ouverte|DOPEN
50|Secours : porte non fermée|DCLOSE
52|Secours : temps maximal dépassé|RESC|C41.
53|ML1 ouvert à l'étage|MAG
54|Court-circuit ML1|MAG
55|Piston : stop haut (hydraulique)|LIMSW|عطل دائم يُمسح يدوياً بعد الفحص.
56|Réarmement incendie|EMERG|B46.
57|Bouton palier bloqué|BTN|B16.
58|Alerte séisme|EMERG|DPM.
59|Autorisation de marche absente 1 (GMV NGV-A3)|HYD|RDY وRUN مفتوحان معاً.
60|Autorisation de marche absente 2 (GMV NGV-A3)|HYD|RDY وRUN مغلقان معاً.
61|Signal NGV au départ|HYD
62|Signal NGV à l'arrêt|HYD
63|UCM externe|UCM
64|Frein resté ouvert|MBR|BR1 وBR2.
65|Frein non ouvert|MBR|BR1 وBR2.
66|SGC erreur 1|GOV
67|SGC erreur 2|GOV
68|Vanne de sécurité|HYD
69|Vanne de descente|HYD
70|Contact limiteur erreur 3|GOV|SGO.
72|UCM|UCM
73|Contact limiteur erreur 1|GOV|SGO والبوبينة A3.
74|Contact limiteur erreur 2|GOV|SGO والبوبينة A3.
75|Erreur i-Valve|HYD|RDY.
76|Interrupteurs d'étage extrême 917 / 918|LIMSW
77|HD / HU|LIMSW
78|Communication codeur CAN|ENC|A05.
79|Apprentissage codeur|WELL
82|Court-circuit CNT|CON
84|Carte ALSK / ALPK absente|LCOM
85|SDB 141|BRIDGE
87|Réarmement inspection cuvette|PIT|يجب تدوير مفتاح KRR مرة والأبواب مغلقة.
88|Court-circuit KL1|BRIDGE
89|Court-circuit KL2|BRIDGE
90|Port CAN du groupe|PAR|A18 وA19 وA20.
91|Temps came mobile (lirpomp)|DCLOSE
92|Communication fond de cuvette (SPB)|LCOM|A19 وA23.
""")

add("Aybey", "Série AC (ACT)", "ACT Kumanda Kartı Hata Listesi (TR)", "https://aybey.com/app/uploads/2021/07/ACT-Kumanda-Karti-Hata-Listesi.pdf", "act", """
1|STOP coupé|CHAIN
2|Contact de porte (130) coupé en marche|DLOCK
3|Serrure (140) coupée en marche|DLOCK
4|Limite basse 817 coupée|LIMSW
5|Limite haute 818 coupée|LIMSW
6|Temps entre étages dépassé|TRAVEL|C08 وC09.
7|Porte ne s'ouvre pas|DOPEN|C04.
8|Temps maximal de verrouillage|DCLOSE|C05.
9|817 et 818 ouverts ensemble|LIMSW
10|Information d'étage incorrecte|MAG
11|Erreur de compteur|MAG
12|Sens codeur incorrect|ENC|بدّل ENA مع ENB.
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
28|Erreur de mise à niveau|MAG|MKU وMKD.
29|Contacteur collé|CON|CNT.
30|Phase manquante|PHNET
31|Ordre des phases|PHSEQ
32|Relais de phase externe|PHNET
33|ML2 ouvert à l'étage|MAG
34|Court-circuit ML2|MAG
35|Phase L1/R absente|PHNET
36|Phase L2/S absente|PHNET
37|Phase L3/T absente|PHNET
38|Pas de mouvement|TRAVEL|C21. اجعله 0 إن كان RUN غير مستعمل.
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
64|Frein resté ouvert|MBR|BR1 وBR2.
65|Frein non ouvert|MBR|BR1 وBR2.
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
H5|Surcharge cabine (AsiriYuk)|OVLOAD|المدخل 804.
H6|818 limite haute absente|LIMSW
H7|817 limite basse absente|LIMSW
H8|Temps petite vitesse dépassé|TRAVEL
H9|Temps grande vitesse dépassé|TRAVEL
H19|Tension basse (DusukVoltaj)|V24|تغذية البطاقة أقل من 17V.
H.22|Défaut variateur (SURUCU HATA)|VFDF|المدخل ST.
H.24|Séisme (Deprem)|EMERG|المدخل 815.
H.25|Incendie (Yangin)|EMERG
H.26|UCM|UCM|الإعداد 51. بعد إصلاح السبب: ESC مدة 5 ثوانٍ.
Uygun Konuma Al|Mettre en position correcte (817 et 818 coupés)|LIMSW
TersYondeHareket|Mouvement en sens inverse|MAG|بدّل مكان ML1 وML2. ثم ESC مدة 5 ثوانٍ.
istemDisiHareket|Mouvement involontaire|UCM|بعد إصلاح السبب: ESC مدة 5 ثوانٍ.
M.Freni Hatasi|Frein moteur|MBR|الإعداد 43 والمدخل BRK. بعد إصلاح السبب: ESC مدة 5 ثوانٍ.
Sinyal Kisa Devre|Court-circuit signaux d'afficheur|V24|قصر في أسلاك شاشات الطوابق أو الكابينة.
ML KisaDevre|Court-circuit ML1 / ML2|MAG
[R] Faz Hatasi|Phase R absente|PHNET
[S] Faz Hatasi|Phase S absente|PHNET
[T] Faz Hatasi|Phase T absente|PHNET
Enkoder Hatasi|Défaut codeur|ENC
Reg.Bob.Birakmadi|Bobine du limiteur restée collée|GOV|بعد إصلاح السبب: ESC مدة 5 ثوانٍ.
""")

add("STEP", "F5021B", "Manual F5021B (EN)", "https://www.mrlift.com.tr/stepf5021b.pdf", "mr_stepf5021b", """
01|Échéance d'entretien dépassée|SRV
02|Chaîne de sécurité ouverte|CHAIN
03|Fin de course haut atteint|LIMSW
04|Fin de course bas atteint|LIMSW
05|Porte ne s'ouvre pas (8 essais)|DOPEN
06|Porte ne se ferme pas (8 essais)|DCLOSE
07|Contact de serrure palière ponté|BRIDGE|القفل يبقى مغلقاً 3 ثوانٍ بعد فتح الباب.
08|Communication cabine (CAN)|LCOM
09|Défaut variateur (entrée X9)|VFDF
10|Interrupteur de ralentissement haut|LIMSW
11|Interrupteur de ralentissement bas|LIMSW
13|Interrupteur d'extrémité|LIMSW
15|Étage extrême incohérent|LIMSW
16|Ralentissement haut trop court|LIMSW|زد المسافة حسب السرعة الاسمية.
17|Ralentissement bas trop court|LIMSW|زد المسافة حسب السرعة الاسمية.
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
31|Glissement : mouvement à l'arrêt|UCM|الإنكودر يرى حركة والمصعد متوقف: افحص الفرامل والحبال.
32|Sécurité coupée en marche|CHAIN|قد يكون السبب قفل باب.
33|Serrure de porte pontée|BRIDGE
34|Contacteur moteur 1 (K1)|CON|Y2 وX15.
35|Contacteur de frein (K8)|MBR|Y0 وX17.
36|Contacteur moteur 2 (K2)|CON|Y3 وX16.
37|Relais de serrure|BRIDGE
38|Contact de frein|MBR|X22 وX23.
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
