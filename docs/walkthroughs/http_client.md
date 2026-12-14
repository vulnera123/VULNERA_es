# Creación del paquete core y el cliente HTTP

## Objetivo principal
Vamos a construir el mensajero de Vulnera, es decir, es una pieza de código que se encarga básicamente de apuntar todo lo que ve en nuestra página, si la web contesta, qué etiquetas manda, qué cookies deja y si te manda a otra dirección. Al volver te entrega una ficha a modo de resumen de todo lo que ha visto.
## Porqué instalamos esto
Porque Vulnera no puede analizar nada sin antes tener algo que analizar. El mensajero consigue las muestras y los análisis de después (cabeceras, cookies, certificados) las examinan.
## Utilidad en Vulnera
Es la base de todo en Vulnera, si falla (se cae una web), se cae Vulnera entera por eso tenemos que tener cuidado a la hora de preparar esto.
