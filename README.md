# Sarcopenia en personas mayores: algoritmo EWGSOP2 en Python


**[Abrir la clasificador de sarcopenia](https://vcerdagana.github.io/sarcopenia-ewgsop2/Clasificador-Sarcopenia.html)**


Resumen de una investigación de la que fui coautora durante mi carrera de Enfermería (Universidad Santo Tomás, 2023) y una implementación en Python del algoritmo EWGSOP2 que usamos para clasificar la sarcopenia.

> Los resultados del estudio provienen de datos reales que recopilamos en 2023 con 47 personas mayores. Aquí se muestran solo agregados: el repositorio no contiene datos individuales de pacientes, y el código se prueba con datos simulados.

![Nivel de sarcopenia en las 47 personas evaluadas](img/niveles_sarcopenia_estudio.png)

## El estudio

Estudio descriptivo transversal con 47 personas mayores de 65 años o más del Programa de Salud Cardiovascular de un CESFAM de la Región Metropolitana, aprobado por un comité ético-científico. Medimos fuerza con dinamómetro, velocidad de marcha en 4 metros, levantarse 5 veces de una silla y masa muscular apendicular con una ecuación antropométrica. También aplicamos el Índice de Barthel y el cuestionario SARC-F.

## Resultados

| Nivel de sarcopenia | Personas | % |
|---|---|---|
| Sin sarcopenia | 25 | 53,2% |
| Probable | 3 | 6,4% |
| Confirmada | 11 | 23,4% |
| Severa | 8 | 17,0% |

El 46,8% presentó algún nivel de sarcopenia. El SARC-F dio baja probabilidad en 16 de las 19 personas con sarcopenia confirmada o severa: como tamizaje, subestimó los casos.

## Qué hace el código

| Archivo | Qué hace |
|---|---|
| `ewgsop2.py` | Calcula la masa muscular apendicular (MMA) con la ecuación de Lera et al. (2014), el índice MMA/talla² y clasifica a cada persona según EWGSOP2 |
| `01_algoritmo_ewgsop2.ipynb` | Explica los criterios y los prueba con cuatro personas ficticias, una por nivel |
| `02_datos_simulados.ipynb` | Aplica el algoritmo a 300 personas simuladas y mide cuánto cambia el resultado según el punto de corte de masa muscular |
| `03_resultados_del_estudio.ipynb` | Grafica los resultados agregados del estudio y compara el SARC-F con EWGSOP2 |

Ejemplo de uso:

```python
from ewgsop2 import clasificar

clasificar(sexo="M", edad=78, peso=55, talla=1.55, altura_rodilla=46,
           circ_pantorrilla=31, circ_cadera=96, fuerza=13,
           velocidad_marcha=0.95, silla_seg=16)
# 'Sarcopenia confirmada'
```

## Limitaciones

- Muestra pequeña de un solo CESFAM, por lo que los resultados no se pueden generalizar.
- Algunas personas con artrosis, artritis o cirugías recientes de rodilla o cadera tuvieron dificultades en las pruebas físicas.
- El artículo no informa el punto de corte de masa muscular. El código lo deja como parámetro, con los valores de Lera et al. (2015) para MMA estimada con ecuación (7,45 kg/m² en hombres y 5,88 kg/m² en mujeres).

## Cómo ejecutarlo

```bash
pip install -r requirements.txt
jupyter notebook
```

## Referencias

- Lera L, et al. Predicción de la masa muscular apendicular esquelética basado en mediciones antropométricas en adultos mayores chilenos. *Nutr Hosp.* 2014;29(3):611-617.
- Lera L, et al. Estimación y validación de puntos de corte de índice de masa muscular esquelética para la identificación de sarcopenia en adultos mayores chilenos. *Nutr Hosp.* 2015;31(3):1187-1197.
- Ministerio de Salud de Chile. Resumen ejecutivo de la Guía de Práctica Clínica de Sarcopenia.

## Coautora

**Valentina Paz Cerda Gana**: enfermera con especialidad en Ciencia de Datos (Talento Digital para Chile, 2026).
[LinkedIn](https://www.linkedin.com/in/valentina-paz-cerda-gana-73a887364/) · [GitHub](https://github.com/vcerdagana)
