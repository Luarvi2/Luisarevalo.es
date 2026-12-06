# La IA en el mantenimiento: la respuesta ya está escrita

> En mantenimiento aeronáutico (MRO), la pista del próximo fallo suele estar en miles de partes de texto libre que nadie ha leído. Cómo llevar la IA a esos datos aunque vivan en redes aisladas, y lo que puede cambiar para el negocio.

- URL: https://luisarevalo.es/blog/ia-mro/
- Idioma / Language: Español
- Autor / Author: Luis Arévalo
- Fecha / Date: 2026-11-19

19 de noviembre de 2026 · 5 min de lectura

40.000 partes de mantenimiento. Nadie los ha leído todos. Y la respuesta al próximo fallo probablemente ya está ahí.

En mantenimiento aeronáutico, lo que en el sector llamamos MRO, he visto este problema muchas veces, sobre todo en aviación militar. La información que permite anticipar una avería no suele estar en un cuadro de mando. Está en texto libre: lo que escribió un técnico al cerrar una reparación, una observación en un informe de pruebas, una pieza que se cambió dos veces en el mismo mes.

## El problema no es la falta de datos

Es que no se pueden explotar. Por seguridad, esos registros viven en redes aisladas, sin conexión a internet. Eso descarta casi todas las herramientas de IA del mercado. Y revisarlos a mano no escala: si cada registro lleva tres minutos, 40.000 registros son unas 2.000 horas. Más de un año de trabajo de un ingeniero, solo para leer.

Así que se analiza una muestra, se tira de memoria y de experiencia, y los patrones que se repiten despacio pasan desapercibidos hasta que se convierten en un avión en tierra.

## Llevar la IA a los datos, no los datos a la IA

Hoy ya es técnicamente posible. Los grandes proveedores de nube tienen regiones aisladas para cargas gubernamentales y clasificadas. Por ejemplo, en Estados Unidos, AWS ofrece Amazon Bedrock dentro de ellas a través de conexiones privadas. El tráfico no sale a internet, los documentos no se mueven de su almacenamiento cifrado y el modelo no aprende de ellos.

Sobre esa base, un ingeniero puede preguntar en lenguaje normal: «¿Qué averías del sistema hidráulico vuelven a aparecer en menos de 50 horas de vuelo después de repararse?». El sistema agrupa partes que describen el mismo fallo con palabras distintas, detecta componentes que fallan cada vez antes, marca registros incoherentes y cita el documento del que sale cada conclusión.

Es como tener a un compañero que se ha leído todo el archivo, se acuerda de cada página y, cuando te dice algo, te enseña de dónde lo ha sacado.

## El impacto en el negocio

Pongamos números a un caso ilustrativo (las cifras son un ejemplo, no de ningún programa real):

- **Lectura y clasificación:** de unas 2.000 horas de revisión manual a un primer análisis completo en horas. El ingeniero solo valida los casos que el sistema señala.
- **Cobertura:** del análisis por muestreo al 100 % de los registros.
- **Disponibilidad:** si detectar una tendencia a tiempo evita unos pocos días de avión en tierra al año, la inversión se justifica sola. Una parada no programada siempre cuesta más que una intervención planificada.

Y lo que no sale en una hoja de cálculo:

- Decisiones basadas en todo el histórico, no en la memoria de quien lleva más años.
- Conocimiento que no se pierde cuando un técnico veterano se jubila.
- Mejor calidad de los datos, porque los errores de registro salen a la luz.
- Seguridad desde el diseño, no como obstáculo.

## Hacia dónde creo que va esto

Creo que el mantenimiento será una de las primeras áreas de la aviación donde la IA entre de verdad, precisamente porque no vuela: ayuda a decidir en tierra, y la decisión final sigue siendo de una persona con licencia. Lo que más cambiará no será la herramienta, sino la pregunta: dejaremos de preguntar «¿qué ha fallado?» para preguntar «¿qué va a fallar?».

La IA no sustituye al técnico. Le devuelve el tiempo que pasaba buscando para que lo dedique a decidir.

Te dejo una pregunta: ¿cuántos datos de tu organización están guardados, protegidos y sin leer?

Versión ampliada de un post que publiqué en LinkedIn. El ejemplo de 40.000 registros es inventado y no corresponde a ningún programa real. La opinión y las previsiones son mías.
