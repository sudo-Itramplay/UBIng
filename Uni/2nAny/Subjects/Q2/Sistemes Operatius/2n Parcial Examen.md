---
assignatura: SO
tags:
  - tipus/parcial
  - assignatura/SO
---

# 2n Parcial Examen

- ![](https://remnote-user-data.s3.amazonaws.com/oIzRFLIWg18r3i4x7By2-RdM8O1-yYf3sH5D6N-Ts4n6Af54ytrTCLXaqe7zF-k-doVkx6z2s6fA5xs99QL-PlDZQQN_ovQIqT_0pHkn3xnqBjtjkBD8V1hL18B90uuW.png)
  - **Q:** Explica el propósito de la constante FILEPATH en el programa y cómo interviene en el funcionamiento global.
    - Ruta i nom arxiu compartit.
    - S'utilitzara com a arxiu temporal per mmap com a suport per a la zona de memòria compartida
  - **Q:** Analiza los parámetros pasados a mmap en la llamada mostrada: ¿qué significado tiene cada uno de los atributos (addr, SIZE, PROT_READ|PROT_WRITE, MAP_SHARED, fd, offset)?
    - PATH :addr
    - SIZE: mida a mapejar
PROT: proteccions per memòria (read/write)
    - FLAG: si és shared, provate, anonymous
    - FD: el file descriptor amb que es fara la escriptura
    - OFFSET: desplaçament dins del fitxer per començar el mapeig
  - **Q:** Identifica y enumera los mecanismos de comunicación entre procesos presentes en el código. Para cada uno, indica las líneas concretas donde se usan.
    - Pipe
      - Líneas: 26-28
    - Comunicación por memoria compartida
      - Líneas: 21-23
    - Senyal
      - Líneas: 26 (kill)
  - **Q:** ¿Cuál es la función de la instrucción strcpy(addr, buf)? Explica qué consigue en términos de intercambio de datos.
    - Copia una cadena de caracteres desde buf a addr
      - Termina la copia con un carácter nulo
    - Permite el intercambio de datos entre buffers
    - Facilita la manipulación de cadenas en memoria
- ![](https://remnote-user-data.s3.amazonaws.com/MHjMjSvoOZfOEW-ztWay5MqG91jdqjfoE2IosocDc-BZ3e0krO3A43vNASf-3hd0mPnlV8-fTqutA15bhxIlDlQKxwsO63uxWHqP96tIUvZIXfpv8RfYYa2-mtSuwv4X.png)
  - **Q:** Desde el punto de vista de la memoria, ¿en qué se diferencia un hilo de un proceso?¿Porqué aquí usamos hilos en este caso?
    - Proces: Instància de programa
    - Fil: Unitat basica d'execució dins un mateix procès
  - ¿Qué es una “rebanada de tiempo” (time slice) y cómo garantiza el planificador la progresión de ambos observadores?
  - Explica brevemente el algoritmo Round Robin y por qué es adecuado para este problemaExplica brevemente el algoritmo Round Robin y por qué es adecuado para este problema de conteo concurrente.
  - Explica la diferencia entre memoria virtual y memoria física.
  - Define “marco” (frame) y “página” (page) y su relación en paginación.
  - ¿En qué consiste el Copy-On-Write (COW) y cómo optimiza operaciones en memoria?
