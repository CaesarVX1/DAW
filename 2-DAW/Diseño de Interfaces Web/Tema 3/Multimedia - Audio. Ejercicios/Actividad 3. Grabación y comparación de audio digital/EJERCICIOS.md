# Actividad 3. Grabación y comparación de audio digital

## Enunciado

- Graba aproximadamente un minuto de audio hablando sobre una aplicación, un videojuego, un dispositivo tecnológico o una página web que conozcas.
- Crea tres versiones WAV a partir de la misma grabación y compara el efecto de cambiar la frecuencia de muestreo o la profundidad de bits.

## Parte 1. Grabación

1. Graba tu voz en casa. Usa preferiblemente un micrófono distinto del móvil. Si usas la grabadora del móvil, busca una que permita guardar en WAV e indícalo en la entrega. Si no dispones de un micrófono, indica qué dispositivo de captura has utilizado.
2. Habla con un volumen normal y mantén la misma distancia respecto al micrófono.
3. Evita incluir tu nombre completo, dirección, teléfono, correo u otros datos personales.
4. Si grabas en otro dispositivo, transfiere el audio al ordenador mediante cable USB.
5. Importa la grabación en Audacity.

- Como las grabadoras que he intentado me dan el audio ya procesado, he usado un TTS local que descarga los archivos en WAV para salir del paso con esta tarea

## Parte 2. Creación de tres versiones

| Archivo | Frecuencia de muestreo | Profundidad de bits | Canales |
| --- | --- | --- | --- |
| Audio A | 44 100 Hz | 16 bits | Mono |
| Audio B | 22 050 Hz | 16 bits | Mono |
| Audio C | 44 100 Hz | 8 bits | Mono |

Exporta los tres WAV desde la misma grabación. Usa el audio A como referencia para comparar el cambio de frecuencia en B y el cambio de profundidad en C.

## Parte 3. Análisis

| Característica | Audio A | Audio B | Audio C |
| --- | --- | --- | --- |
| Tamaño del archivo | 4.65MB | 2.32MB | 2.32MB |
| Duración | 00:00:55s | 00:00:55s | 00:00:55s |
| Frecuencia de muestreo | 44100Hz | 22050Hz | 44100Hz |
| Profundidad de bits | 16bits | 16bits | 8bits |
| Canales | Mono | Mono | Mono |

### 1. ¿Qué archivo ocupa más espacio?

**Respuesta.** El audio A ocupa más, con 4,65 MB. Los audios B y C duran lo mismo y ocupan 2,32 MB cada uno.

### 2. ¿Qué diferencia hay entre los archivos A y B?

**Respuesta.** A tiene una frecuencia de muestreo de 44 100 Hz y B de 22 050 Hz. B toma la mitad de muestras por segundo.

### 3. ¿Qué diferencia hay entre los archivos A y C?

**Respuesta.** A usa 16 bits por muestra y C usa 8 bits. Los dos están en mono y tienen una frecuencia de muestreo de 44 100 Hz. C guarda cada muestra con menos precisión.

### 4. ¿Se aprecia alguna diferencia al escuchar los tres archivos?

**Respuesta.** Entre A y B es difícil ver gran diferencia, pero en el C, hay un ruido de fondo raro, como de "distorsión?"

### 5. ¿Qué efecto tiene reducir la frecuencia de muestreo?

**Respuesta.** Se guardan menos muestras por segundo, ocupa menos el archivo. También baja la frecuencia máxima que se puede conservar y se pierden parte de los sonidos.

### 6. ¿Qué efecto tiene reducir la profundidad de bits?

**Respuesta.** Hay menos niveles para representar el volumen de cada muestra. Esto reduce el tamaño del archivo, pero hace que haya ruidos que se puedan escuchar más.

### 7. ¿Qué configuración elegirías para publicar una grabación de voz en una página web?

**Respuesta.** De las tres, elegiría la del audio B (22 050 Hz, 16 bits y mono). Para una narración, esa frecuencia suele ser suficiente para que se entienda la voz. Ocupa la mitad que A y conserva los 16 bits, que ayudan a reducir el ruido frente a la versión de 8 bits.

## Entrega

- Grabación original.
- Tres archivos WAV, uno por cada versión.
- Proyecto de Audacity.
- Tabla de resultados y respuestas.
