# Actividad 6. Preparar audio para una página web
**CE3.2, CE3.5 y CE3.7**

## Enunciado
Una empresa quiere publicar en su web una entrevista en WAV, pero el archivo ocupa demasiado. Prepara una versión optimizada para la página.

1. Importa la entrevista WAV en Audacity y comprueba sus propiedades.
2. Exporta una copia en MP3 y compara el tamaño de los dos archivos.
3. Comprueba que el MP3 se reproduce correctamente.
4. Crea una página HTML que permita reproducir el audio.

Usa el código de partida facilitado en Moodle.

```html
<audio controls>
    <source src="entrevista.mp3" type="audio/mpeg">
    Tu navegador no soporta audio HTML5.
</audio>
```

## Preguntas

1. ¿Qué función tiene el atributo `controls`?
   **Respuesta.** Muestra en pantalla los controles visibles del reproductor de audio (reproducir/pausar, barra de progreso, volumen, etc.) para que el usuario pueda manejarlo.

2. ¿Qué función tiene el elemento `source`?
   **Respuesta.** Indica la ubicación (`src`) y el tipo de archivo de audio (`type`) que debe cargar el navegador, permitiendo incluso poner varias fuentes alternativas si se quisiera.

3. ¿Qué formato has elegido y por qué?
   **Respuesta.** **MP3**, porque ofrece compresión con pérdida, reduce drásticamente el tamaño respecto a `WAV` manteniendo una calidad más que suficiente para voz/entrevistas y es compatible de forma amplia en navegadores web.

4. ¿Qué ventajas tiene utilizar un archivo comprimido para una página web?
   **Respuesta.** Reduce el tiempo de carga de la página, ahorra ancho de banda/datos tanto al servidor como al visitante y facilita una reproducción más fluida.

5. ¿Qué sucedería si la ruta del archivo fuera incorrecta?
   **Respuesta.** El navegador no encontrará el archivo de audio, el reproductor aparecerá sin pista o con error y no se reproducirá el sonido (mostrando, si acaso, el texto alternativo).
