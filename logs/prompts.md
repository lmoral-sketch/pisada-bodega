# Registro de prompts

**Repositorio del trabajo:** https://github.com/lmoral-sketch/pisada-bodega

Ahí están el código de la simulación, los cuatro experimentos, los resultados en JSON y la
presentación. El repositorio es público: no hace falta cuenta ni permisos para abrirlo.

---

Exigido por el enunciado del Trabajo 2: *«El detalle de prompts usados para resolver el
trabajo»*. El formato sigue el del repositorio de ejemplo del profesor
(`github.com/jabtools/tiempo`), con dos campos propios: **defectos conocidos** y **propuestas
no aprobadas**.

---

## 2026-11-25 | agente: Claude Code (claude-opus-5)

- **Prompt:** «tengo que hacer un segundo trabajo, tiene que ver con la materia que hemos
  hablado te mandare el enunciado y los modulos que tengo disponible en canvas» + el PDF del
  enunciado y las capturas de los módulos de Canvas.
- **Cambios:** lectura del enunciado y contraste con el material del ramo ya digerido en
  `NOTAS.md`. Se extrajeron los requisitos duros: dos colas en serie, una estación con s ≥ 3,
  modelo no calculable con las fórmulas del ramo, pruebas de carga para determinar límites,
  mejoras simuladas, y una presentación —no un informe— que expongan los cinco integrantes.
- **Defectos conocidos:** el enunciado remite a una rúbrica que no viene adjunta; se pidió al
  equipo buscarla en Canvas. Tampoco se dispone del «Soporte Práctico de TEORÍA DE COLAS» de
  la Unidad 3, que podría traer ejemplos de Ciw que el profesor espera ver.
- **Propuestas no aprobadas:** ninguna.

## 2026-11-25 | agente: Claude Code (claude-opus-5)

- **Prompt:** elección del proceso a modelar entre cuatro alternativas; se eligió el centro de
  distribución de Pisada.
- **Cambios:** diseño del modelo de tres estaciones en serie y de las cuatro razones por las
  que no es analíticamente tratable.
- **Defectos conocidos:** ninguno en esta etapa.
- **Propuestas no aprobadas:** se descartaron urgencias de un CESFAM, taller de neumáticos y
  cocina de comida rápida. El centro de distribución se eligió porque da continuidad al
  Trabajo 1 y permite derivar los parámetros del catálogo ya construido.

## 2026-11-25 | agente: Claude Code (claude-opus-5)

- **Prompt:** «dale, arma el repo».
- **Cambios:**
  - Repositorio nuevo con entorno virtual, `ciw==3.2.7` y `matplotlib==3.11.2`.
  - `modelo/parametros.py`: jornada, perfil horario de llegadas en cinco tramos, las tres
    estaciones con su distribución y su justificación escrita, buffer con bloqueo, SLA y
    parámetros económicos.
  - `modelo/red.py`: construcción de la red en Ciw y el `Schedule` del turno escalonado.
  - `modelo/simular.py`: ejecución, réplicas y extracción de W, Wq, L, Lq, ρ y bloqueo.
  - `modelo/economia.py`: costos mensuales, utilidad, punto de equilibrio y costo de los
    atrasos.
  - Tres experimentos: modelo base, pruebas de carga y comparación de mejoras.
  - `AGENTS.md`, `README.md` y este registro.
- **Defectos conocidos:**
  - **Dos errores propios detectados y corregidos durante el desarrollo.** Primero,
    `ciw.dists.Lognormal` recibe la media y la desviación de la **normal subyacente**, no las
    observadas: pasarle 4,5 y 1,8 directamente habría producido tiempos de 97 minutos en vez
    de 4,5. Se agregó `parametros_lognormal()` para la conversión. Segundo, el experimento
    E-03 pasaba el horizonte a `replicar()`, lo que hacía que **siguieran entrando pedidos
    después del cierre**: la base daba 60 % de cumplimiento en vez de 93 % y ninguna
    comparación era válida. Se corrigió y se volvió a correr todo.
  - El costo de $3.500 por despacho tardío es un supuesto sin respaldo. En vez de defenderlo,
    E-03 lo trata como variable y calcula desde qué valor cada mejora se financia sola.
  - El modelo no representa ausentismo, errores de picking que obliguen a rehacer el pedido,
    ni quiebres de stock. Son simplificaciones declaradas.
- **Propuestas no aprobadas:** ninguna.

## 2026-11-25 | agente: Claude Code (claude-opus-5)

- **Prompt:** «Sí, ármala» — la presentación, que es el entregable principal del Trabajo 2.
- **Cambios:**
  - `experimentos/g00_graficos.py`: cinco gráficos con la paleta UTEM, con el celeste de la
    Facultad de Ingeniería predominante. Perfil de llegadas, curva de degradación,
    utilización y bloqueo, comparación de escenarios y punto de equilibrio.
  - `experimentos/g01_presentacion.py`: **genera** `docs/presentacion.html`, 15 láminas, en
    vez de escribirlas a mano. Las cifras se leen de `resultados/*.json`, de modo que si un
    experimento cambia la presentación queda al día volviendo a correr el script. Es la regla
    4 de `AGENTS.md` aplicada al entregable: en el Trabajo 1 tres cifras quedaron desfasadas
    por copiarlas entre documentos.
  - Reparto: las quince láminas están asignadas a los cinco integrantes, con el nombre de
    quien expone al pie de cada una, porque el enunciado exige que expongan todos.
  - La presentación cubre los cuatro puntos que el enunciado enumera: el problema, las
    decisiones de diseño, una lámina de evidencia de cumplimiento de los requerimientos, y la
    justificación de supuestos y cálculos.
- **Defectos conocidos:**
  - La fuente Aptos no está instalada en el equipo donde se generaron los gráficos, así que
    matplotlib usó la alternativa. El manual de identidad admite Montserrat como alternativa
    y la presentación HTML sí la carga desde Google Fonts.
  - La `ρ` del encabezado de la tabla se renderizaba como «P» por el `text-transform:
    uppercase`. Corregido excluyendo esos encabezados de la transformación.
  - No se ha incorporado la rúbrica: sigue sin estar disponible. La estructura de la
    presentación sigue el orden en que el enunciado enumera los requisitos, no una
    ponderación.
- **Propuestas no aprobadas:** ninguna.

## 2026-11-25 | agente: Claude Code (claude-opus-5)

- **Prompt:** «dame las preguntas que puede hacer el profesor con sus respuestas» + «revísalo nuevamente todo desde inicio a fin, ve si cumple con todo lo necesario para la entrega».
- **Cambios:**
  - `docs/defensa.md`: 18 preguntas probables con su respuesta, todas con las cifras reales del trabajo y la ruta del archivo donde verificarlas.
  - **Auditoría contra el enunciado, que encontró dos brechas y las cerró:**
    1. El enunciado pide *«simular con los nuevos resultados y presentar conclusiones»*. E-03 comparaba las mejoras a volumen fijo, pero **no se había repetido el barrido de carga con la mejora aplicada**. Se agregó `e04_limite_mejorado.py`: el límite de servicio pasa de 242 a 302 pedidos/día, un 25 % más, que aporta $8.772.400 de margen mensual contra $942.153 de costo.
    2. Un objetivo específico nombra los parámetros como *«λ, μ, T, s»* y el trabajo los tenía implícitos. Se agregó `tabla_parametros()` y `T_horizonte_horas()` a `modelo/parametros.py`, más una lámina con esa notación.
  - La numeración de las láminas pasó a ser automática, para no renumerar a mano al insertar.
  - Corregida la alineación de los encabezados numéricos de las tablas.
- **Defectos conocidos:**
  - E-04 habilita el argumento económico más fuerte del trabajo y **llegó al final**: si se hubiera corrido antes, E-03 se habría planteado de otra forma. Queda como está porque el recorrido —primero el supuesto débil, después el argumento que no depende de él— es honesto y vale como relato.
  - La rúbrica sigue sin estar disponible.
- **Propuestas no aprobadas:** ninguna.

## 2026-12-02 | agente: Claude Code (claude-opus-5)

- **Prompt:** la rúbrica de evaluación del Trabajo 2 en PDF.
- **Cambios:** auditoría del trabajo contra los cinco criterios de la rúbrica, que pondera
  Modelado 20 %, Parámetros y CIW 20 %, Mejoras y re-simulación 20 %, Entregables 10 % y
  **Presentación y defensa 30 %**.
  - `docs/rubrica.md`: cada criterio mapeado a su evidencia concreta, más una sección de
    flancos declarados.
  - **Reparto equilibrado de láminas.** La rúbrica puntúa que todos expongan «de forma
    equilibrada» y castiga la «participación desigual». Gabriel tenía cuatro láminas y Bianca
    dos; la lámina del perfil de demanda pasó a Bianca y ahora son **tres por integrante**.
  - **Reproducibilidad verificada, no supuesta.** El nivel «Excelente» del criterio 4 pide un
    repositorio «100 % reproducible». Se agregó `ejecutar_todo.py` y se comprobó clonando el
    repositorio en un directorio limpio, creando el entorno desde `requirements.txt` y
    ejecutando: `SLA = 92,8802 %`, idéntico al del repositorio original.
- **Defectos conocidos:**
  - La rúbrica llegó cuando el trabajo ya estaba hecho. Coincidió bien con lo construido, pero
    dos ajustes —el reparto y la verificación de reproducibilidad— salieron de leerla, no del
    enunciado. Haberla pedido antes habría sido mejor.
  - Los tres flancos conocidos siguen en pie y están declarados: tiempos de servicio
    estimados, costo del atraso supuesto, y ausencia de reproceso y ausentismo en el modelo.
- **Propuestas no aprobadas:** ninguna.

## 2026-12-02 | agente: Claude Code (claude-opus-5)

- **Prompt:** «la subio hace poco la rubrica, verifica en ese documento que no haya cambiado nada. ademas dale una ultima revisada total del trabajo y enviame la presentacion final» + «y el guion de ayuda para cada uno».
- **Cambios:**
  - **Verificado que el enunciado no cambió:** se comparó el PDF recién descargado contra el original. Mismo MD5 (`5925acc8…`), byte por byte, y sin diferencias de texto.
  - Revisión final: repositorio limpio y sincronizado, las siete imágenes que referencia la presentación existen, 17 láminas, tres por integrante, los tres colores del manual y la tipografía correctos, y los cuatro apartados exigidos presentes.
  - `docs/Presentacion-Bodega-Pisada.pdf`: las 17 láminas impresas a PDF apaisado 16:9 (1200×675 pt), para subir o compartir sin depender del HTML y su carpeta de recursos.
  - `docs/guion-exposicion.md`: qué dice cada integrante lámina por lámina, con los tiempos, las indicaciones de coordinación entre quienes exponen en desorden y dos reglas para las preguntas.
- **Defectos conocidos:**
  - El PDF de la presentación se genera con un script fuera del repositorio, porque requiere Chrome y puppeteer y no corresponde sumarlos como dependencias (regla 6). El HTML sigue siendo la fuente; el PDF hay que regenerarlo a mano si cambian las láminas.
  - La lámina 16 la expone Matías y viene después de las tres de Lucas: queda una transición fuera de orden que el guion advierte pero que conviene ensayar.
- **Propuestas no aprobadas:** ninguna.

## 2026-12-02 | agente: Claude Code (claude-opus-5)

- **Prompt:** «el guion hazlo de corrido, que ninguno se interrumpa ej integrante 1 de 1 a 4 integrante2 de 5 a 8 etc».
- **Cambios:**
  - Reasignadas las láminas 13 y 16 para que cada integrante exponga un bloque **consecutivo**
    y no vuelva a tomar la palabra: Catalina 2–4, Gabriel 5–7, Bianca 8–10, Matías 11–13 y
    Lucas 14–16, más la portada y el cierre compartidos. Antes Matías tenía 11, 12 y 16, con
    las tres de Lucas en medio.
  - El corte también quedó mejor por tema: Matías cierra su bloque presentando las cinco
    intervenciones, que es la consecuencia directa de su diagnóstico, y Lucas termina con el
    argumento más fuerte, el límite después de la mejora.
  - `docs/guion-exposicion.md` reescrito con el orden nuevo, y cada bloque ahora **termina
    nombrando a quien sigue**, para que las entregas no dejen silencios.
  - Regenerado `docs/Presentacion-Bodega-Pisada.pdf` con los nombres actualizados al pie.
- **Defectos conocidos:** el reparto sigue siendo de tres láminas por persona, pero los
  bloques no duran exactamente lo mismo: el de Gabriel es el más denso y el de Catalina el más
  liviano. El guion lo advierte para que lo compensen al ensayar.
- **Propuestas no aprobadas:** ninguna.

## 2026-12-02 | agente: Claude Code (claude-opus-5)

- **Prompt:** «podrias dejar el guion en pdf».
- **Cambios:** `docs/Guion-Exposicion-Bodega-Pisada.pdf`, 14 páginas tamaño Carta, generado
  desde `guion-exposicion.md` con la identidad UTEM. El bloque de cada integrante **empieza en
  página nueva**, de modo que cada uno puede imprimir solo sus dos hojas. El texto que se dice
  en voz alta va destacado en celeste y las notas para el expositor en verde, para que no se
  confundan al leer de reojo mientras se expone.
- **Defectos conocidos:** igual que el PDF de la presentación, se genera con un script fuera
  del repositorio porque requiere Chrome y puppeteer. El Markdown sigue siendo la fuente; si
  cambia el guion, el PDF hay que rehacerlo.
- **Propuestas no aprobadas:** ninguna.

## 2026-12-02 | agente: Claude Code (claude-opus-5)

- **Prompt:** «intercambia el rol de gabriel con bianca, que bianca diga lo mas denso».
- **Cambios:** intercambiados los bloques 5–7 y 8–10. **Bianca** toma el bloque denso —por qué
  el modelo no es calculable, los parámetros en notación del ramo y las distribuciones— y
  **Gabriel** toma la demanda, la economía y los indicadores. Los bloques siguen siendo
  consecutivos y de tres láminas.
  Actualizados también los nombres dentro del guion: las frases de entrega entre uno y otro,
  las notas al expositor, las referencias cruzadas entre láminas y el reparto del cierre.
  Regenerados los dos PDF.
- **Defectos conocidos:** ninguno nuevo.
- **Propuestas no aprobadas:** ninguna.

## 2026-12-04 | agente: Claude Code (claude-opus-5)

- **Prompt:** «puedes agregarle una anexo al pdf donde este el link por si acaso del repo».
- **Cambios:**
  - **Lámina 18, «Anexo — dónde está todo»**: el enlace al repositorio, qué hay en cada
    carpeta y los dos comandos para reproducir los resultados. No la expone nadie: queda en
    pantalla durante las preguntas, de modo que si el profesor pide ver el código ya está
    proyectado dónde buscarlo.
  - El enlace al repositorio también encabeza ahora `logs/prompts.md`, y por lo tanto su PDF.
  - Regenerados los tres PDF y actualizado el guion con una nota sobre la lámina 18.
- **Defectos conocidos:** ninguno nuevo. Verificado que la cadena `pisada-bodega` aparece en
  el texto extraíble de los dos PDF que se entregan.
- **Propuestas no aprobadas:** ninguna.
