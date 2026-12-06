# El proceso que crees tener y el que de verdad tienes

> Tu proceso tiene un diagrama y decenas de variantes. Con process mining se ven todas, y con ellas el dinero que se pierde en retrabajos y, sobre todo, en esperas. Un ejemplo de mantenimiento aeronáutico y lo que añade la IA.

- URL: https://luisarevalo.es/blog/process-mining/
- Idioma / Language: Español
- Autor / Author: Luis Arévalo
- Fecha / Date: 2026-12-05

5 de diciembre de 2026 · 6 min de lectura

Tu proceso tiene un diagrama. En tus sistemas tiene decenas de variantes, a veces cientos.

Lo he visto en casi todas las empresas en las que he trabajado. El procedimiento oficial dibuja un camino limpio de cinco o seis pasos. Luego miras cómo se han tramitado de verdad los últimos miles de casos y aparece otra cosa: pasos que se repiten, aprobaciones que vuelven atrás, casos que se quedan días parados esperando a alguien o a algo. Y casi siempre se cumple la misma regla: la mayoría de los casos sigue un puñado de caminos, y el resto, una minoría, concentra buena parte del coste.

![Comparación de dos diagramas. A la izquierda, el proceso oficial: recepción, inspección, reparación, prueba y liberación, en línea recta. A la derecha, el proceso real con los mismos pasos unidos por muchas flechas: vueltas de la prueba a la reparación, repeticiones de la inspección y esperas de días por piezas y aprobaciones.](https://luisarevalo.es/img/process-mining-es.png)

_El camino que dibujamos y el camino que vivimos. Lo caro casi nunca está en los pasos, sino entre ellos._

## Qué es el process mining, en dos líneas

Cada sistema de la empresa (el ERP, el sistema de mantenimiento, el de compras) deja un rastro: qué caso, qué actividad y cuándo. El process mining toma ese rastro y reconstruye cómo funciona de verdad el proceso, con todas sus variantes, en lugar de cómo creemos que funciona.

Es como la caja negra de un avión, pero de un proceso: no te cuenta lo que debía pasar, sino lo que pasó.

## Dónde se pierde el valor

Cuando ves todas las variantes juntas, el dinero perdido aparece en dos sitios.

### 1. Los cambios

Bucles de retrabajo, pedidos que se modifican después de lanzarse, tareas que se reasignan tres veces, una inspección que hay que repetir porque faltaba un dato. Cada vuelta atrás cuesta horas de alguien y, además, alarga el caso entero.

### 2. Los tiempos muertos

Este es el que más sorprende. Si comparas el tiempo que alguien trabaja de verdad en un caso con el tiempo total que tarda en cerrarse, la diferencia suele ser enorme. En muchos procesos que he analizado, el trabajo real era una fracción pequeña del total. El resto era espera: una pieza que no llega, una firma pendiente, un caso en la bandeja de alguien que está de vacaciones.

Solemos optimizar los pasos, porque es donde está la gente trabajando. Pero el dinero se escapa entre los pasos, donde no hay nadie mirando.

## Un ejemplo de mantenimiento

Pongamos un taller que repara componentes de avión (las cifras son ilustrativas, no de ningún taller real). Recibe unas 2.000 órdenes al año. El camino oficial es sencillo: recepción, inspección, reparación, prueba y liberación.

Al reconstruir el proceso con los datos, aparecen, entre otras, estas variantes:

- **El camino feliz:** el 60 % de las órdenes, unos 12 días de media.
- **«Esperando pieza»:** el 18 % se queda parado antes de la reparación, de media 9 días más.
- **«Prueba fallida»:** el 7 % falla la prueba, vuelve a reparación y se prueba otra vez. Unas 6 horas más de técnico y 5 días más de calendario.

Ninguna de estas variantes aparece en el procedimiento. Todas aparecen en los datos.

## Ponerle euros

Aquí es donde el process mining deja de ser un dibujo bonito y empieza a interesar a dirección. La cuenta es sencilla:

**número de casos de la variante × tiempo extra × coste de ese tiempo**

Con el ejemplo anterior:

- **Retrabajo:** 140 órdenes × 6 horas × 80 € la hora ≈ 67.000 € al año.
- **Espera de piezas:** 360 órdenes × 9 días = más de 3.200 días de componente parado. Si cada día de un componente fuera de servicio cuesta 150 € (en repuestos de reserva, alquileres o penalizaciones), son unos 490.000 € al año.

El retrabajo es lo que todo el mundo ve y lo que se intenta mejorar primero. La espera, que nadie tiene en su lista de tareas, cuesta siete veces más. Y si el componente que espera es el que deja un avión en tierra, la cifra se dispara.

Por eso conocer todas las variantes es tan valioso: te dice dónde está el dinero antes de decidir dónde poner el esfuerzo.

## Dónde entra la IA

El process mining no es nuevo. Lo que está cambiando es lo que podemos hacer cuando ya vemos el proceso real:

- **Explicar por qué aparece cada variante.** La IA puede cruzar las variantes con el tipo de pieza, el proveedor, el turno o el cliente y decirte qué tienen en común los casos que se desvían.
- **Leer lo que el registro no dice.** El sistema sabe que una orden estuvo parada nueve días, pero el porqué suele estar en un comentario de texto libre. Es lo que conté en [La IA en el mantenimiento: la respuesta ya está escrita](https://luisarevalo.es/blog/ia-mro/): esa información existe, solo que nadie tenía tiempo de leerla.
- **Avisar antes de que pase.** Con el historial de variantes, un modelo puede predecir qué orden abierta tiene muchas papeletas de acabar en «esperando pieza» y proponer la siguiente acción: pedir el repuesto hoy y no dentro de una semana.

Y un aviso: los ahorros de una mejora también hay que medirlos bien. Si quitas una espera y el plazo baja, comprueba que no ha bajado por otra cosa. Escribí sobre eso en [¿De verdad sabes cuánto te ha aportado la IA?](https://luisarevalo.es/blog/medir-impacto/).

## Hacia dónde creo que va esto

Creo que en dos o tres años el process mining dejará de ser un proyecto puntual de unos meses y se convertirá en algo continuo, como un sistema de monitorización: el proceso se observará solo, y la IA avisará cuando un caso empiece a salirse del camino, no tres meses después en un informe.

Y hay algo más. A medida que los agentes de IA hagan parte del trabajo, ellos también dejarán un rastro de actividades. El process mining será una de las mejores formas de saber qué hacen de verdad nuestros agentes, qué caminos siguen y dónde se atascan. Auditaremos a los agentes como hoy auditamos los procesos.

Mi consejo es sencillo: no optimices el proceso que dibujaste, sino el que vives.

Una pregunta para ti: ¿sabes cuántas variantes tiene el proceso más importante de tu equipo, y cuánto tiempo pasa cada caso esperando?
