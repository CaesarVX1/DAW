# Actividad 2. Identificación de formatos de audio
## Enunciado
- Consigue cinco archivos de audio de formatos distintos, preferiblemente MP3, WAV, OGG, AAC/M4A o FLAC. Cada archivo debe durar más de un minuto.
- Usa el Explorador de archivos de Windows y Audacity para completar la tabla.
- Responde las preguntas de forma razonada y entrega la tabla rellena.

## Tabla de los archivos

| Dato | Archivo 1 | Archivo 2 | Archivo 3 | Archivo 4 | Archivo 5 |
| --- | --- | --- | --- | --- | --- |
| Nombre | [Deorro - Andele (Official Video) \[Ultra Music\].ogg](<Formatos (Varios Formatos)/Deorro - Andele (Official Video) [Ultra Music].ogg>) | [Keep It Simple.wav](<Formatos (Varios Formatos)/Keep It Simple.wav>) | [Tiësto & KSHMR feat. VASSY - Secrets (Original Mix).flac](<Formatos (Varios Formatos)/Tiësto & KSHMR feat. VASSY - Secrets (Original Mix).flac>) | [Vicetone feat. Kat Nestel - Angels \[Premiere\].m4a](<Formatos (Varios Formatos)/Vicetone feat. Kat Nestel - Angels [Premiere].m4a>) | [Walls, Waor - Perro Callejero (Videoclip Oficial).mp3](<Formatos (Varios Formatos)/Walls, Waor - Perro Callejero (Videoclip Oficial).mp3>) |
| Extensión | .ogg | .wav | .flac | .m4a | .mp3 |
| Tamaño en KB o MB | 12.6MB | 44.5MB | 57.8MB | 3.30MB | 6.28MB |
| Duración | 03:56 | 02:42 | 04:27 | 03:34 | 02:44 |
| Frecuencia de muestreo | 48000Hz | 48000Hz | 48000Hz | 44100Hz | 48000Hz |
| Canales | 2 (estéreo) | 2 (estéreo) | 2 (estéreo) | 2 (estéreo) | 2 (estéreo) |
| Profundidad de bits, si se puede consultar | 16bits, PCM | 32bits, flotante | 32bits, flotante | No se puede ver en Audacity, el programa no abre el .m4a | 32bits, flotante |
| Formato de codificación, si se conoce (PCM, MP3, AAC, FLAC…) | Vorbis | PCM | FLAC | AAC-LC | MP3 |

## Preguntas finales

### 1. ¿Qué archivo ocupa más espacio?

Calcula el tamaño por minuto de cada archivo y compara los resultados.

**Respuesta.** Divido el tamaño del archivo entre su duración en minutos. Para usar la duración en segundos, aplico esta fórmula:

`Tamaño por minuto (MB/min) = tamaño (MB) × 60 / duración (s)`

| Archivo | Cálculo | Tamaño por minuto |
| --- | --- | --- |
| Andele | 12,6 × 60 / 236 | 3,20 MB/min |
| Keep It Simple | 44,5 × 60 / 162 | 16,48 MB/min |
| Secrets | 57,8 × 60 / 267 | 12,99 MB/min |
| Angels | 3,30 × 60 / 214 | 0,93 MB/min |
| Perro Callejero | 6,28 × 60 / 164 | 2,30 MB/min |

El que más ocupa en total es *Secrets*, con 57,8 MB. Si comparo lo que ocupa cada minuto, *Keep It Simple* ocupa más, con 16,48 MB/min.

### 2. ¿Qué archivos utilizan compresión con pérdida?

**Respuesta.** *Andele* (Vorbis), *Angels* (AAC) y *Perro Callejero* (MP3). Estos formatos reducen el tamaño descartando parte de la información del audio.

### 3. ¿Qué archivos utilizan compresión sin pérdida?

**Respuesta.** *Secrets* usa FLAC, que comprime el audio y permite recuperar todas las muestras originales. *Keep It Simple* está en WAV con PCM y guarda el audio sin comprimir.

### 4. ¿Los archivos con mayor tamaño tienen necesariamente mejor calidad? Justifica tu respuesta.

**Respuesta.** El tamaño también depende de la duración y de cómo se codificó el audio. Si convierto un MP3 a WAV, el archivo puede ocupar más, pero no recupera lo que se perdió al crear el MP3

### 5. ¿Por qué puede interesar utilizar MP3 en una web en lugar de WAV?

**Respuesta.** Un MP3 ocupa menos que un WAV con PCM. Esto hace que consuma menos datos
