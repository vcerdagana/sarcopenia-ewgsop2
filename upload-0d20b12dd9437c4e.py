"""
Clasificación de sarcopenia según el algoritmo EWGSOP2.

Puntos de corte tomados del protocolo del estudio:
- Fuerza baja: dinamometría < 27 kg en hombres y < 16 kg en mujeres,
  o más de 15 segundos para levantarse 5 veces de una silla.
- Rendimiento físico bajo: velocidad de marcha <= 0,8 m/s.

Masa muscular apendicular (MMA): ecuación antropométrica para adultos
mayores chilenos de Lera et al. (2014), Nutr Hosp 29(3):611-617.

Índice de masa muscular apendicular (IMMA) = MMA / talla².
Su punto de corte no aparece en el artículo del estudio, así que queda
como parámetro. Por defecto se usan los valores de Lera et al. (2015),
Nutr Hosp 31(3):1187-1197, para MMA estimada con la ecuación.
"""

# Puntos de corte
CORTE_FUERZA_KG = {"H": 27.0, "M": 16.0}       # baja si es menor
CORTE_SILLA_SEG = 15.0                          # baja si es mayor
CORTE_MARCHA_MS = 0.8                           # bajo si es menor o igual

# Lera et al. (2015): puntos de corte de IMMA en kg/m²
CORTE_IMMA_ECUACION = {"H": 7.45, "M": 5.88}    # MMA estimada con la ecuación
CORTE_IMMA_DEXA = {"H": 7.19, "M": 5.77}        # MMA medida con DEXA

NIVELES = [
    "Sin sarcopenia",
    "Probable sarcopenia",
    "Sarcopenia confirmada",
    "Sarcopenia severa",
]


def _validar_sexo(sexo):
    sexo = str(sexo).strip().upper()
    if sexo not in ("H", "M"):
        raise ValueError("sexo debe ser 'H' (hombre) o 'M' (mujer)")
    return sexo


def masa_muscular_apendicular(peso, altura_rodilla, circ_pantorrilla,
                              fuerza, circ_cadera, sexo, edad):
    """MMA en kg (Lera et al., 2014).

    peso en kg, altura de rodilla, circunferencias de pantorrilla y
    cadera en cm, fuerza de prensión en kg, edad en años.
    La constante de sexo (3,417) solo se suma en hombres.
    """
    sexo = _validar_sexo(sexo)
    constante_sexo = 3.417 if sexo == "H" else 0.0
    return (0.107 * peso
            + 0.251 * altura_rodilla
            + 0.197 * circ_pantorrilla
            + 0.047 * fuerza
            - 0.034 * circ_cadera
            + constante_sexo
            - 0.020 * edad
            - 7.646)


def indice_masa_muscular(mma, talla):
    """IMMA en kg/m², con talla en metros."""
    return mma / talla ** 2


def clasificar(sexo, edad, peso, talla, altura_rodilla, circ_pantorrilla,
               circ_cadera, fuerza, velocidad_marcha, silla_seg=None,
               cortes_imma=CORTE_IMMA_ECUACION):
    """Devuelve el nivel de sarcopenia según EWGSOP2.

    1. Sin fuerza baja: sin sarcopenia.
    2. Fuerza baja: probable sarcopenia.
    3. Fuerza baja y masa muscular baja: sarcopenia confirmada.
    4. Lo anterior y rendimiento físico bajo: sarcopenia severa.
    """
    sexo = _validar_sexo(sexo)

    fuerza_baja = fuerza < CORTE_FUERZA_KG[sexo]
    if silla_seg is not None and silla_seg > CORTE_SILLA_SEG:
        fuerza_baja = True
    if not fuerza_baja:
        return NIVELES[0]

    mma = masa_muscular_apendicular(peso, altura_rodilla, circ_pantorrilla,
                                    fuerza, circ_cadera, sexo, edad)
    masa_baja = indice_masa_muscular(mma, talla) < cortes_imma[sexo]
    if not masa_baja:
        return NIVELES[1]

    if velocidad_marcha <= CORTE_MARCHA_MS:
        return NIVELES[3]
    return NIVELES[2]


def clasificar_tabla(df, cortes_imma=CORTE_IMMA_ECUACION):
    """Agrega MMA, IMMA y nivel de sarcopenia a un DataFrame.

    Columnas necesarias: sexo, edad, peso, talla, altura_rodilla,
    circ_pantorrilla, circ_cadera, fuerza, velocidad_marcha y,
    opcionalmente, silla_seg.
    """
    df = df.copy()
    df["mma_kg"] = [
        masa_muscular_apendicular(f.peso, f.altura_rodilla,
                                  f.circ_pantorrilla, f.fuerza,
                                  f.circ_cadera, f.sexo, f.edad)
        for f in df.itertuples()
    ]
    df["imma_kg_m2"] = df["mma_kg"] / df["talla"] ** 2
    tiene_silla = "silla_seg" in df.columns
    df["nivel"] = [
        clasificar(f.sexo, f.edad, f.peso, f.talla, f.altura_rodilla,
                   f.circ_pantorrilla, f.circ_cadera, f.fuerza,
                   f.velocidad_marcha,
                   silla_seg=f.silla_seg if tiene_silla else None,
                   cortes_imma=cortes_imma)
        for f in df.itertuples()
    ]
    return df
