# Actividad 4. Eliminación del ruido de fondo
**CE3.3, CE3.5 y CE3.7**

## Enunciado
Graba un mensaje de unos 30 segundos en un entorno con ruido de fondo constante.

1. Busca un lugar donde se oiga un ventilador, el aire acondicionado o el ventilador de un ordenador.
2. Graba unos 10 segundos sin hablar para registrar solo el ruido ambiental.
3. Graba a continuación un mensaje de voz de unos 30 segundos y mantén el micrófono en la misma posición.
4. Importa la grabación en Audacity.
5. Selecciona el fragmento inicial que contiene solo el ruido y obtén su perfil.
6. Aplica la reducción de ruido al resto de la grabación y compara el resultado con el original.
7. Exporta el resultado a MP3.

- Lo he vuelto a hacer con una herramienta TTS que viene con ruido de fondo incluido, pero el resto lo he hecho con audacity lo que se pedía.

## Preguntas
1. ¿Por qué necesitamos seleccionar un fragmento que contenga solamente ruido?
   **Respuesta:** Audacity usa eso para crear un perfil del ruido de fondo. Así lo reconoce y reduce en el resto de la grabación.

2. ¿Qué sucede si seleccionamos un fragmento donde también se escucha la voz?
   **Respuesta:** Puede confundir parte de la voz con el ruido. Al hacerlo, puede quitar detalles de la voz y hacer que suene más apagada o poco natural.

3. ¿Ha desaparecido completamente el ruido?
   **Respuesta:** No. En el tramo inicial, donde solo hay ruido, el nivel baja unos 6 dB después de procesarlo. Sigue habiendo ruido de fondo, pero se escucha más tenue.

4. ¿Qué sucede si aplicamos una reducción demasiado intensa?
   **Respuesta:** También se puede perder parte de la voz. Algunas palabras pueden sonar metálicas o menos claras. (Me pasó en uno de los intentos probando el perfil de ruido y lo que reduzco)

5. ¿Qué diferencias encuentras entre la grabación original y la procesada?
   **Respuesta:** Las dos duran unos 43 segundos. En la procesada, el nivel baja más al principio, cuando solo hay ruido, que en los tramos donde hay voz. Por eso la voz queda más destacada respecto al fondo.

## Entrega

- Grabación original.
- Trabajo realizado en Audacity y resultado exportado en MP3.
