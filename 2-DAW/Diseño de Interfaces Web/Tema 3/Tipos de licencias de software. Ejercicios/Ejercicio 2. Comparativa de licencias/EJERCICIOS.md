# Ejercicio 2. Comparativa de licencias

## Enunciado

Compara GPLv3, AGPLv3, LGPLv3, BSD de 3 cláusulas, Apache 2.0 y MPL 2.0. Indica con qué versión de GPL se puede combinar cada una y qué obligaciones tiene.

## Comparativa

En la tabla, «compatible» significa que se puede distribuir un programa que combine código de las dos licencias cumpliendo ambas. En las columnas miro primero **GPLv2 exclusiva** y luego **GPLv3**.

| Licencia | Qué tengo que respetar | ¿Con GPLv2 exclusiva? | ¿Con GPLv3? |
| --- | --- | --- | --- |
| GPLv3 | Si distribuyo una versión derivada, tengo que entregarla bajo GPLv3 y ofrecer el código fuente correspondiente. | No. | Sí. |
| AGPLv3 | Además de las obligaciones al distribuir, si publico una versión modificada como servicio web, tengo que ofrecer su código fuente a los usuarios del servicio. | No. | Sí, mediante la cláusula especial de ambas licencias. La parte AGPL conserva la obligación del acceso por red. |
| LGPLv3 | Puedo usar la biblioteca desde un programa de otra licencia si el usuario puede cambiarla o volver a enlazarla. Si distribuyo cambios en la biblioteca, se mantienen sus condiciones. | No para combinar el código en una sola obra. El enlace se rige por los permisos de la LGPLv3. | Sí. La LGPLv3 parte de GPLv3 y le añade permisos. |
| BSD de 3 cláusulas | Puedo incluir el código en un proyecto libre o cerrado. Conservo los avisos y evito usar el nombre de los autores como publicidad sin permiso. | Sí. | Sí. |
| Apache 2.0 | Puedo distribuir el código modificado sin abrir todo mi proyecto. Conservo los avisos y señalo los cambios. La licencia concede permisos sobre ciertas patentes y los retira en caso de determinadas demandas por patentes. | No. Sus condiciones sobre patentes no encajan con GPLv2. | Sí. El programa combinado se distribuye bajo GPLv3 y conserva los avisos de Apache que correspondan. |
| MPL 2.0 | Si distribuyo el programa, tengo que ofrecer el código de los archivos cubiertos por MPL, incluidos sus cambios. Los demás archivos pueden tener otra licencia. | Sí, si se cumplen las condiciones de la sección 3.3 y el código admite licencias secundarias. | Sí, con esa misma condición. |

Por ejemplo, si un programa dice **«GPLv2 o posterior»**, puedo elegir GPLv3 para combinarlo con otro código GPLv3. Si dice **«solo GPLv2»**, esa opción no está disponible.

La diferencia entre LGPL, AGPL y MPL se ve en qué parte debo compartir y cuándo. Con LGPL miro sobre todo la biblioteca y cómo se enlaza. Con AGPL también cuenta el acceso por red a una versión modificada. Con MPL me fijo en los archivos que están cubiertos por esa licencia.

