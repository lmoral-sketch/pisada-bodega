# Guion de la exposición

Qué dice cada uno, lámina por lámina. El texto en cursiva se puede decir casi literal, pero
**conviene decirlo con palabras propias**: la rúbrica evalúa la defensa, y se nota cuando
alguien recita.

Cada integrante expone **tres láminas seguidas** y no vuelve a tomar la palabra hasta el
cierre. Nadie interrumpe a nadie.

**Duración objetivo:** 15 minutos.

| Quién | Láminas | Minutos | Tema |
|---|---|---|---|
| Quien abra | 1 | 0:00 – 0:30 | Portada |
| **Catalina Araniz** | **2 – 4** | 0:30 – 3:15 | El problema y el sistema |
| **Bianca Torres** | **5 – 7** | 3:15 – 6:00 | Por qué hay que simular |
| **Gabriel Araya** | **8 – 10** | 6:00 – 8:45 | La demanda, el dinero y los números |
| **Matías Torres** | **11 – 13** | 8:45 – 11:30 | Los límites y el diagnóstico |
| **Lucas Mora** | **14 – 16** | 11:30 – 14:15 | Qué hacer y cuánto vale |
| Los cinco | 17 | 14:15 – 15:00 | Conclusiones |
| — | 18 | durante las preguntas | Anexo: dónde está el repositorio |

**Lo que viene después es lo que más pesa:** las preguntas. Cada uno debería leer
[`defensa.md`](defensa.md) completo, no solo su parte, porque el profesor puede preguntarle a
cualquiera sobre cualquier lámina.

---

# Lámina 1 — Portada · quien abra

> *"Buenas tardes. Somos Catalina, Gabriel, Bianca, Matías y Lucas. Vamos a presentar la
> simulación del centro de distribución que prepara los pedidos de Pisada, la tienda que
> construimos en el Trabajo 1.*
>
> *El objeto de estudio no es la bodega: es la red de colas que hay detrás."*

---

# CATALINA · Láminas 2 a 4 · El problema y el sistema

## Lámina 2 — El problema por resolver

> *"La bodega prepara 300 pedidos al día con seis operarios. No se pierde ningún pedido:
> todos salen. El problema es **cuándo** salen.*
>
> *Hoy el 92,9 % se despacha el mismo día. El 7,1 % restante queda para el día siguiente, y
> eso cuesta cerca de un millón novecientos mil pesos al mes.*
>
> *La pregunta que vinimos a responder no es si hay que contratar a alguien. Es **dónde** y
> **cuándo**."*

**Si preguntan de dónde salen los 300 pedidos:** es el volumen de un comercio electrónico
chileno de tamaño medio; está justificado en el modelo económico, que ve Gabriel.

## Lámina 3 — El sistema modelado

> *"Tres estaciones en serie. El pedido entra por picking, donde tres operarios recorren la
> bodega y recogen los productos. Pasa a empaque, donde dos personas arman la caja. Y termina
> en control, donde una sola persona verifica y etiqueta.*
>
> *Dos detalles que son el corazón del modelo.*
>
> *El primero: entre empaque y control hay una mesa con espacio para cinco cajas. Cuando se
> llena, el empacador que termina una caja **no puede soltarla** y queda bloqueado. Deja de
> trabajar aunque tenga pedidos esperando.*
>
> *El segundo: las llegadas no son constantes. Siguen el perfil horario real del comercio,
> con dos crestas."*

**Señala con el cursor** la mesa entre empaque y control al decirlo.

## Lámina 4 — Cumplimiento de los requerimientos

> *"Antes de entrar en los resultados, esta lámina muestra dónde se cumple cada cosa que
> pedía el enunciado.*
>
> *Dos colas en serie: tenemos tres. Una estación con tres o más servidores: picking tiene
> tres. El modelo no calculable con las fórmulas del ramo: eso lo explica Bianca ahora. Los
> indicadores de colas, las pruebas de carga y la re-simulación están todos, y vamos a pasar
> por cada uno.*
>
> *Bianca."*

> **Catalina:** esta lámina es un índice, no un tema. No te detengas más de treinta segundos.
> Cerrar nombrando a Bianca hace limpia la entrega.

---

# BIANCA · Láminas 5 a 7 · Por qué hay que simular

## Lámina 5 — Por qué no se puede resolver con fórmulas

> *"El enunciado pide que el modelo no sea fácilmente calculable. El nuestro no lo es por
> cuatro razones, y cada una basta por sí sola.*
>
> *Primero: ningún servicio es exponencial. Usamos una lognormal y dos Erlang. Las fórmulas
> M/M/s y las redes de Jackson exigen servicio exponencial.*
>
> *Segundo: las llegadas no son homogéneas. Jackson exige tasa constante, y la nuestra cambia
> cinco veces en el día.*
>
> *Tercero: el buffer es finito y bloquea. Eso acopla las estaciones: dejan de ser
> independientes, y ya no se puede resolver nodo por nodo.*
>
> *Y cuarto, el más terminante: las fórmulas describen el equilibrio de largo plazo. Nuestra
> bodega **nunca llega ahí**. Abre vacía, se llena en la cresta y se vacía al cierre. Lo que
> medimos es un transitorio de diez horas."*

## Lámina 6 — Los parámetros en la notación del ramo

> *"Acá están los parámetros de entrada con los nombres del ramo.*
>
> *Lambda es la misma en las tres estaciones, treinta pedidos por hora, porque la red es en
> serie y sin pérdidas: todo lo que entra a picking termina pasando por control.*
>
> *Mu es la tasa de un servidor. En picking, un operario hace trece coma tres pedidos por
> hora; multiplicado por tres operarios, la estación rinde cuarenta. En control, una persona
> hace treinta y tres coma tres, y como es sola, esa es toda la capacidad de la estación.*
>
> *Miren la última columna. En la cresta de las cinco de la tarde el control da **rho igual a
> 1,14**. La fórmula dice que la cola crece sin límite.*
>
> *Lo que la fórmula **no** puede decir es cuánto crece en esas dos horas. Eso lo responde la
> simulación."*

> **Bianca:** esta es la lámina técnicamente más densa del trabajo. Ve despacio, columna por
> columna. Si el profesor va a interrumpir, va a ser acá.

## Lámina 7 — De dónde sale cada distribución

> *"Elegimos cada distribución por la **forma** de la tarea, no por conveniencia.*
>
> *Picking es desplazamiento: el operario camina a buscar productos que pueden estar en
> cualquier parte. La mayoría de los pedidos se resuelve cerca de la media, pero uno con dos
> productos en pasillos opuestos la triplica. Eso es una cola derecha larga: lognormal.*
>
> *Empaque y control son secuencias fijas. Armar la caja, proteger, poner la guía, sellar:
> cuatro sub-tareas parecidas una tras otra. Eso es exactamente una Erlang, que es la suma de
> k etapas. El número de fases no es decorativo: **una Erlang con k fases tiene un k-ésimo de
> la varianza** de una exponencial de la misma media. Elegir k es elegir cuánta dispersión
> tiene la tarea.*
>
> *Y un detalle que casi nos cuesta caro: la librería recibe los parámetros de la normal
> subyacente, no la media observada. Pasarle 4,5 directamente habría dado tiempos de 97
> minutos. Lo detectamos verificando, y está documentado.*
>
> *Gabriel sigue con la demanda y los números."*

> Ese párrafo del error **dilo**. Mostrar un error propio detectado y corregido suma.

---

# GABRIEL · Láminas 8 a 10 · La demanda, el dinero y los números

## Lámina 8 — La demanda tiene forma

> *"Este es el perfil horario de llegadas. La media es de treinta pedidos por hora, pero
> arranca en veinticuatro, baja a veinte en la hora de colación y sube a treinta y ocho en la
> cresta previa al corte del courier.*
>
> *Si hubiéramos usado el promedio, el modelo habría parecido sano. **El sistema no falla en
> el promedio: falla en la cresta.** Modelar la forma de la demanda, y no solo su media, es lo
> que deja ver el problema."*

## Lámina 9 — El negocio tiene que cerrar

> *"El enunciado pide que los parámetros hagan viable el negocio, así que hicimos la cuenta
> completa.*
>
> *Cada pedido deja seis mil pesos de margen logístico. Eso no es el margen del negocio: es lo
> que queda después del costo del producto, la comisión de la pasarela, el marketing y el
> envío. Es lo que la bodega tiene que cubrir.*
>
> *Contra eso, seis operarios, el arriendo y los insumos suman casi trece millones al mes.
> Queda una utilidad de treinta y tres millones ochocientos mil.*
>
> *Dos números para quedarse: preparar un pedido cuesta **mil seiscientos sesenta y cinco
> pesos**, y el punto de equilibrio está en **sesenta y ocho pedidos diarios**. Operan a
> trescientos. El negocio cierra con holgura."*

## Lámina 10 — Los indicadores del día típico

> *"Estos son los indicadores de teoría de colas, por estación, sobre treinta réplicas.*
>
> *Picking y empaque se ven cómodos: utilización de 0,74 y 0,78. El control está en **0,86**,
> claramente más cargado.*
>
> *Pero miren la última columna, que no es un indicador clásico y lo agregamos nosotros: **el
> empaque queda bloqueado en el 9,8 % de los pedidos**. Casi uno de cada diez.*
>
> *El pedido completo demora veinte minutos de media y treinta y ocho coma seis en el
> percentil noventa y cinco.*
>
> *Y una advertencia honesta: entre días, el cumplimiento varía de 88,7 a 96,2 por ciento. Esa
> dispersión es parte del resultado, no ruido que escondamos.*
>
> *Matías."*

> **Gabriel:** el párrafo del rango es importante. Reportar la dispersión y no solo el
> promedio es exactamente lo que el ramo enseña.

---

# MATÍAS · Láminas 11 a 13 · Los límites y el diagnóstico

## Lámina 11 — Hasta dónde aguanta

> *"Escalamos la demanda completa, conservando el perfil horario, para encontrar el límite.*
>
> *La degradación no es un escalón: es una pendiente. A doscientos cuarenta y dos pedidos
> diarios cumplimos el noventa y cinco por ciento. Hoy estamos en trescientos, con noventa y
> dos coma nueve: **ya estamos por sobre el límite de servicio**.*
>
> *Y la bodega sigue procesando hasta cerca de cuatrocientos ochenta pedidos diarios, aunque
> con un sesenta y siete por ciento a tiempo.*
>
> *Esa distancia es el dato: **la bodega puede con el doble de lo que alcanza a despachar a
> tiempo**. Capacidad y cumplimiento son cosas distintas, y solo se ven midiéndolas por
> separado."*

## Lámina 12 — El cuello, y el síntoma que engaña

> *"A la izquierda, la utilización por estación a medida que sube la carga. El control satura
> primero: es el cuello.*
>
> *A la derecha, el bloqueo del empaque, que crece con la carga hasta casi un tercio de los
> pedidos.*
>
> *Y acá está lo interesante. Un jefe de bodega mirando el piso vería al **empacador**
> detenido con una caja en la mano, y pediría más espacio en la mesa. El empaque es la
> estación que se **ve** sufrir.*
>
> *Pero el bloqueo no es el problema: es el cuello del control propagándose hacia atrás."*

## Lámina 13 — Cinco intervenciones

> *"Con ese diagnóstico probamos cinco cosas distintas, todas con las mismas semillas para que
> la comparación sea limpia.*
>
> *Arriba, el cumplimiento. Abajo, el bloqueo del empaque. Las dos barras celestes son las que
> llegan a la meta del noventa y cinco por ciento: agregar una persona en control, y el turno
> escalonado.*
>
> *Pero fíjense en la última barra de abajo, la del tercer operario en empaque. Lucas les
> cuenta por qué dos de estas cinco no sirvieron.*
>
> *Lucas."*

---

# LUCAS · Láminas 14 a 16 · Qué hacer y cuánto vale

## Lámina 14 — Lo que no funcionó

> *"Dos de las cinco no sirvieron, y las dejamos en el trabajo a propósito.*
>
> *La primera: agrandar la mesa de despacho, de cinco a quince cajas. El bloqueo cae de nueve
> coma ocho por ciento a cero coma cuatro. Y el cumplimiento **no mejora ni un punto**.*
>
> *¿Por qué? Porque la cola no desaparece: se traslada. La espera en el control sube de 3,84 a
> 5,19 minutos. Arreglamos lo que se veía y el sistema quedó igual.*
>
> *La segunda: un tercer operario en empaque. Sube el cumplimiento cuatro décimas y
> **triplica** el bloqueo, a veintiséis por ciento. Alimenta más rápido una estación que no
> puede absorberlo. Cuesta un sueldo completo y empeora la operación.*
>
> *Esta la pusimos como control experimental: queríamos mostrar qué pasa al reforzar donde no
> está el cuello."*

## Lámina 15 — El número sobre el que decidir

> *"Nuestra propuesta es reforzar el control con una segunda persona **solo entre las dos y
> las siete de la tarde**, más la mesa grande. Cumplimiento de 92,9 a 95,1 por ciento, bloqueo
> a cero, por novecientos veinte mil pesos al mes.*
>
> *¿Por qué no contratar a alguien jornada completa? Porque logra lo mismo y cuesta más. Y
> porque con jornada completa el rho del control caería a cero coma cuarenta y cuatro: esa
> persona estaría ociosa más de la mitad del día. **La demanda tiene cresta; la capacidad
> debería tenerla también.**
>
> *El gráfico responde la pregunta incómoda. Nosotros supusimos que un despacho tardío cuesta
> tres mil quinientos pesos, y ese es el supuesto más débil del trabajo. En vez de defenderlo,
> lo invertimos: **¿desde qué costo cada mejora se paga sola?**
>
> *El turno escalonado se financia si un atraso cuesta más de cinco mil doscientos cuarenta y
> un pesos. Ese es el número sobre el que la empresa decide, y no depende de lo que nosotros
> hayamos supuesto."*

## Lámina 16 — El límite, después de la mejora

> *"Y acá está el argumento más fuerte, que además no depende de ningún supuesto nuestro.*
>
> *Volvimos a correr el barrido completo de carga, ahora con la mejora aplicada. El límite de
> servicio pasa de doscientos cuarenta y dos a **trescientos dos pedidos diarios**: un
> veinticinco por ciento más de capacidad útil.*
>
> *Esos sesenta pedidos diarios adicionales aportan ocho millones setecientos mil pesos de
> margen al mes, contra novecientos cuarenta y dos mil de costo.*
>
> *En la lámina anterior el retorno dependía de cuánto cuesta un atraso, que es un número que
> inventamos nosotros. **Acá el retorno viene del crecimiento que la mejora habilita**, y eso
> se mide directo. La inversión no solo reduce atrasos: abre espacio para vender más sin
> contratar a nadie más."*

---

# LÁMINA 17 — Cierre · los cinco de pie

Un punto cada uno, en el mismo orden en que expusieron. Cierra quien abrió.

**Catalina:** *"El cuello no era el que se veía. El bloqueo del empaque era el síntoma; la
causa estaba una estación más adelante."*

**Bianca:** *"Capacidad y cumplimiento son cosas distintas. La bodega procesa cuatrocientos
ochenta pedidos diarios y solo cumple hasta doscientos cuarenta y dos."*

**Gabriel:** *"Conviene pagar capacidad por horas, no por jornadas. El turno escalonado logra
lo mismo que una contratación completa a tres cuartos del costo incremental."*

**Matías:** *"Y cuando un supuesto es débil, se convierte en pregunta. En vez de defender
cuánto cuesta un atraso, el modelo entrega el valor desde el cual decidir."*

**Lucas cierra:** *"Las fórmulas del ramo nos dijeron que el control superaba rho igual a uno
en la cresta. La simulación nos dijo cuánto cuesta eso en pesos, y qué hacer al respecto.
Muchas gracias."*

---

## Las entregas entre uno y otro

Cada bloque termina nombrando al que sigue. Es lo único que hay que coordinar y evita el
silencio incómodo:

```
Catalina (lámina 4)  → "Bianca."
Bianca   (lámina 7)  → "Gabriel sigue con la demanda y los números."
Gabriel  (lámina 10) → "Matías."
Matías   (lámina 13) → "Lucas."
Lucas    (lámina 16) → pasa directo al cierre de los cinco
```

## La lámina 18

Es un **anexo**: nadie la expone. Al terminar el cierre, avanzar una lámina más y dejarla en
pantalla durante las preguntas. Muestra el enlace al repositorio y cómo reproducir los
resultados, de modo que si el profesor pide ver el código, ya está proyectado dónde buscarlo.

## Antes de exponer

- [ ] Los cinco leyeron [`defensa.md`](defensa.md) **completo**, no solo su parte
- [ ] Cada uno hizo una pasada de sus tres láminas en voz alta, cronometrando
- [ ] Alguien tiene el repositorio abierto en otra ventana, por si piden ver el código
- [ ] Saben las tres cifras de memoria: **92,9 % · 95,1 % · $5.241**
- [ ] Decidido quién responde si la pregunta no es de nadie en particular

## Dos reglas para las preguntas

**Si no sabes, dilo y ofrece dónde está.** El trabajo documenta dos errores propios que
detectamos nosotros. Inventar una respuesta es el único error que no se puede corregir
después.

**No defiendas lo indefendible.** Los tiempos de servicio son estimaciones, no mediciones. Si
alguien aprieta por ahí, reconocerlo y mostrar que el **comportamiento** del modelo no depende
de esos valores exactos es una respuesta mucho más fuerte que insistir.
