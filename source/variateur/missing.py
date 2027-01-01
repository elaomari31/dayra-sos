"""Models people look for whose fault list we do not have. The app names them and says so. (brand, model, elevator, why)"""
_A = "La liste des défauts n'a pas été trouvée dans une source ouverte. Le manuel Arkel est réservé aux clients."
_N = "La liste des défauts n'a pas été trouvée dans une source ouverte."
MISSING = [
    ("Arkel", "ARCUBE", True, _A), ("Arkel", "ARL-200", True, _A), ("Arkel", "ARL-500", True, _A), ("Arkel", "ARL-700", True, _A),
    ("Hedefsan", "HD One XS", True, "Le manuel ouvert de ce modèle ne contient pas de tableau de défauts."),
    ("Hedefsan", "HD Eko 10", True, "Le manuel ouvert de ce modèle ne contient pas de tableau de défauts."),
    ("Asronik", "Tous modèles", True, "Aucune liste de défauts trouvée. Si l'armoire contient un variateur Yaskawa L1000, chercher son code dans Yaskawa."),
    ("Fuji Electric", "FRENIC-Lift LM2A", True, _N),
    ("KONE", "Tous modèles", True, _N), ("Otis", "Tous modèles", True, _N), ("Schindler", "Tous modèles", True, _N),
    ("Ziehl-Abegg", "ZAdyn / ZETADYN", True, _N), ("Monarch / Inovance", "NICE3000", True, _N),
    ("Yaskawa", "V1000, GA500, GA700", False, _N), ("Schneider Electric", "Altivar 12, 31, 312, 71", False, _N),
    ("Delta", "VFD-E, VFD-M, MS300, C2000", False, _N), ("Rockwell / Allen-Bradley", "PowerFlex", False, _N),
    ("Nidec / Control Techniques", "Unidrive, Commander", False, _N), ("Eaton", "PowerXL", False, _N),
]
