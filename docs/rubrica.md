# La rúbrica, criterio por criterio

Mapa de cada criterio de evaluación contra la evidencia concreta en el repositorio. Sirve para
dos cosas: revisar antes de entregar, y saber qué abrir en pantalla si el profesor pregunta.

**Total: 100 puntos.** El criterio 5 pesa **30 %**, más que ningún otro: la presentación y la
defensa son el eje.

---

## 1 · Modelado y diseño del sistema — 20 pts

> *Realismo, ≥ 2 colas en serie, ≥ 1 cola con s ≥ 3, complejidad no trivial y viabilidad
> económica.*

| Lo que pide el nivel «Excelente» | Dónde está |
|---|---|
| Proceso real bien acotado y coherente | Centro de distribución de Pisada, lámina 2–3 |
| ≥ 2 colas en serie | **Tres** estaciones en serie, lámina 3 |
| ≥ 1 cola con s ≥ 3 | Picking, **s = 3**, lámina 3 y 6 |
| No resoluble con fórmulas analíticas simples | **Cuatro razones independientes**, lámina 5 |
| Ingresos cubren sueldos, operación y dejan margen | Lámina 8: utilidad $33.813.333/mes, equilibrio en **68 pedidos/día** contra 300 reales |

**Dónde verificarlo:** `modelo/parametros.py`, `modelo/economia.py`.

> El nivel «Bueno» se queda en *«algunos costos o supuestos poco detallados»*. Por eso la
> lámina económica muestra la cuenta completa —margen, sueldos, arriendo, insumos, utilidad—
> y no solo el resultado.

---

## 2 · Parámetros y simulación con CIW — 20 pts

> *Justificación de λ, μ, T, s; uso correcto de Python CIW; cálculo de W, L, Wq, Lq, ρ y
> pruebas de límite.*

| Lo que pide | Dónde está |
|---|---|
| Justifica rigurosamente λ, μ, T, s y distribuciones | Lámina **6** con la notación exacta del ramo, lámina 7 con la forma de cada distribución, y `modelo/parametros.py` con la justificación escrita junto a cada número |
| Implementa correctamente en CIW | `modelo/red.py`: `PoissonIntervals`, `Lognormal`, `Erlang`, `queue_capacities`, `Schedule` |
| Obtiene **e interpreta** W, L, Wq, Lq, ρ vinculándolos al proceso | Lámina 9, y la interpretación en las láminas 11 y 13 |
| Pruebas de carga para hallar límites máximos | E-02, lámina 10: límite de servicio **242** y saturación **482** |

> La diferencia entre «Excelente» y «Bueno» acá es la palabra **interpretar**. No basta con
> mostrar la tabla: hay que decir qué significa que el control tenga ρ = 0,86 y el empaque
> 9,8 % de bloqueo. Eso es la lámina 11.

---

## 3 · Análisis de mejoras y re-simulación — 20 pts

> *Diagnóstico de cuellos de botella, propuestas fundamentadas, nueva simulación y
> conclusiones.*

| Lo que pide | Dónde está |
|---|---|
| Identifica con precisión cuellos de botella | Lámina 11: el control, y el bloqueo del empaque como **síntoma** |
| Mejoras concretas y viables, operativas y económicas | E-03: **cinco** intervenciones, lámina 12 |
| **Re-simula y compara escenarios** | E-03 a volumen fijo (lámina 12) **y E-04 repitiendo el barrido completo de carga** (lámina 16) |
| Conclusiones sólidas y accionables | Láminas 13–17 |

**El nivel «Bueno» dice:** *«el contraste cuantitativo antes/después podría profundizarse»*.
Contra eso tenemos dos contrastes, no uno:

- **A volumen fijo:** cumplimiento 92,9 % → 95,1 %, bloqueo 9,8 % → 0 %
- **En capacidad:** el límite de servicio pasa de **242 a 302 pedidos/día**, un 25 % más

Y dos escenarios que **no** funcionaron, documentados como tales (lámina 13). Eso es
diagnóstico, no catálogo.

---

## 4 · Entregables técnicos y trazabilidad — 10 pts

> *Repositorio GitHub reproducible con código/resultados y detalle documentado de prompts.*

| Lo que pide | Dónde está |
|---|---|
| Repositorio limpio y bien estructurado | `modelo/` · `experimentos/` · `resultados/` · `docs/` · `logs/` |
| **100 % reproducible** | `python ejecutar_todo.py` corre los cuatro experimentos, los gráficos y la presentación. **Verificado:** clonado en limpio, instalado desde `requirements.txt` y ejecutado, da `SLA = 92,8802 %`, idéntico al del repositorio. Las semillas son fijas. |
| Registro claro, ordenado y detallado de prompts y flujo de trabajo | `logs/prompts.md`, con fecha, modelo, prompt, cambios, **defectos conocidos** y **propuestas no aprobadas** |

> «Excelente» pide reproducible, no «ejecutable». Por eso está el runner único y por eso se
> verificó desde un clon limpio en vez de suponerlo.

---

## 5 · Presentación, justificación y defensa — 30 pts · **el eje**

> *Estructura exigida, identidad visual UTEM, exposición de todo el grupo y defensa sólida.*

| Lo que pide | Dónde está |
|---|---|
| **Los 4 apartados exigidos** | Problema (lámina 2) · Decisiones de diseño (5–7) · **Evidencia de cumplimiento** (4) · Justificación y supuestos (6–8) |
| Aplica **rigurosamente** el Manual de Identidad Visual UTEM | Celeste `#00B6ED` de la Facultad de Ingeniería predominante, azul `#004EAA` en títulos, verde `#78BF26` en viñetas, Aptos con Montserrat de alternativa, identificador en portada y escudo en el resto |
| Exponen **todos de forma equilibrada** | **Tres láminas por integrante**, más portada y cierre compartidos. El nombre de quien expone va al pie de cada lámina |
| Defiende con solvencia técnica **y económica** | `docs/defensa.md`: 18 preguntas con respuesta y la ruta donde verificar cada cifra |

### El reparto, que la rúbrica puntúa explícitamente

| Integrante | Láminas | Tema |
|---|---|---|
| Catalina Araniz | 2, 3, 4 | El problema, el sistema, cumplimiento de requisitos |
| Gabriel Araya | 5, 6, 7 | Por qué no es calculable, los parámetros, las distribuciones |
| Bianca Torres | 8, 9, 10 | La demanda, la economía, los indicadores |
| Matías Torres | 11, 12, 16 | Pruebas de carga, el cuello, el límite después de la mejora |
| Lucas Mora | 13, 14, 15 | Las intervenciones, lo que no sirvió, el punto de equilibrio |
| Los cinco | 1, 17 | Portada y conclusiones |

> La rúbrica castiga la *«participación desigual»* en el nivel «Suficiente». Tres láminas cada
> uno no deja margen a esa observación.

---

## Lo que podría costarnos puntos

Honestidad sobre los flancos, para no ser sorprendidos:

1. **Los tiempos de servicio son estimaciones razonadas, no mediciones de terreno.** Es el
   supuesto más débil. Respuesta preparada en `defensa.md` §3: el comportamiento del modelo
   no depende de esos valores exactos, y E-02 lo demuestra escalando la demanda un 60 %.
2. **El costo de un despacho tardío ($3.500) es un supuesto sin respaldo.** Por eso E-03 lo
   trata como variable y E-04 construye un argumento que **no depende de él**.
3. **El modelo no incluye reproceso ni ausentismo.** Declarado en `defensa.md` §17.

Las tres están escritas en el trabajo antes de que nadie las pregunte. Un flanco declarado se
defiende; uno escondido se descubre.
