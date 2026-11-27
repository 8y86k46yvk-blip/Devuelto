# Estudio de contenido de Devuelto

Genera y programa las publicaciones de Instagram, Facebook y TikTok de Devuelto
(marca «Devuelto» en Metricool, blogId `8136501`, zona horaria `Atlantic/Canary`).

## Ritmo

3 publicaciones al día, todos los días:

| Hora (Canarias) | Formato | Redes |
|---|---|---|
| 10:00 | Vídeo vertical animado (Reel) | Instagram, Facebook y TikTok |
| 13:00 | Carrusel educativo | Instagram y Facebook (4:5) + TikTok en modo foto (9:16) |
| 18:00 | Vídeo vertical animado (Reel) | Instagram, Facebook y TikTok |

Cada vídeo lleva además su historia de Instagram con el mismo vídeo, 10 minutos después
(permiso de Adrian del 13/11/2026; `publicar.py` ya la mete en el plan).

Las horas salen de las mejores franjas de TikTok en Metricool (picos a las 10, 12 y 18 h).

## Estilo

- Serio, limpio y profesional. Sin muñecos ni personajes. Azul tinta, blanco roto y verde.
- Nunca usar la palabra «IA». Devuelto no es un despacho de abogados: no prometer resultados.
- Cada dato legal se comprueba antes de publicarlo. Nada de inventar casos ni testimonios: los ejemplos
  van como «Imagina…» o «Ejemplo».
- Mezcla que mejor funciona en cuentas de derechos del inquilino: ganchos tipo pregunta, mito/realidad,
  «frases de casero», pasos y checklists, cifras clave y noticias contrastadas.
- Fianza (19 €) y honorarios de inmobiliaria (29 €). CTA siempre a devuelto.app.

## Gancho y arranque (orden de Adrian, 27/11/2026)

Vale para todos los vídeos desde la semana del 7 de diciembre de 2026 y manda sobre lo anterior donde choque. Objetivo:
que nadie pase de largo en los 3 primeros segundos y que el vídeo se vea entero y se comente.

- **La escena `hook` arranca ya en el problema**: nada de saludos, «hoy te contamos», «en este vídeo» ni empezar por
  «Devuelto». El `kicker`, de 1-3 palabras, sitúa el tema («Tu fianza», «Fin de contrato»).
- **El `texto` del hook habla al inquilino de tú y le hace una pregunta directa** que pueda contestar en su cabeza en un
  segundo, con un detalle concreto (una cifra comprobada, una frase de casero, una situación real): «¿Tu casero aún no
  te ha devuelto la fianza?», «¿Te cobraron honorarios al firmar el alquiler?», «¿Sabes cuántos meses tiene tu casero
  para devolverte la fianza?». Máximo 10 palabras, con la palabra clave en `[[verde]]`. Nada de preguntas genéricas
  («¿Quieres ahorrar?»).
- **Bucle abierto**: el hook no da la respuesta (nada de «¿No vas a renovar? [[Avisa a tiempo.]]»): la respuesta llega
  en las escenas siguientes, y siempre llega. Nunca un gancho que el vídeo no cumple.
- **Re-gancho**: en los vídeos de 5 escenas o más, el `titulo` de una escena del medio anticipa lo que viene, concreto
  («Y el plazo que casi nadie conoce», «Ojo con el paso 3»).
- **Pregunta al final**: la última escena antes del CTA (o la última línea del texto, antes del CTA, si no cabe en el
  vídeo) devuelve la pregunta al inquilino, fácil de contestar: «¿Te ha pasado? Cuéntalo en comentarios», «¿Lo
  sabías? Sí o no».
- **Texto de la publicación y `titulo_tiktok`**: la primera línea repite el gancho como pregunta (dentro de los primeros
  125 caracteres).
- **Carruseles**: la `portada` también va en pregunta directa, con las mismas reglas.
- **Tipos de gancho** (anótalos en el comentario de la semana para la revisión de rendimiento): `pregunta` («¿Tu casero
  aún no…?»), `adivina` («¿Cuánto crees que pueden tardar en devolverte la fianza?»), `frase_casero` («“La fianza
  cubre la pintura”. ¿Seguro?»), `error` («¿Firmas la entrega de llaves sin fotos?»), `identidad` («Si vives de
  alquiler, ¿sabes esto?») y `reto` («¿Sabrías decir qué gastos puede descontarte tu casero?»). No repitas el mismo
  tipo en dos vídeos seguidos.
- Se mantienen el tono serio, el aviso legal, la regla de no prometer resultados, nunca «IA» y la comprobación de cada
  dato. Nunca urgencias falsas ni cifras inventadas.

## Proceso semanal

1. Lee `temas.md` para no repetir temas y, si hay datos, mira en Metricool qué publicaciones de la
   semana anterior funcionaron mejor para repetir su formato.
2. Comprueba con búsquedas cualquier dato que pueda haber cambiado (interés legal del dinero, leyes).
3. Escribe `semanas/AAAA-MM-DD.py` (lunes de la semana) con la misma estructura que las anteriores:
   14 vídeos (`v01`–`v14`) y 7 carruseles (`c01`–`c07`).
4. `python3 video.py semanas/X.py` y `python3 carrusel.py semanas/X.py` (salen en `out/X/`).
   Revisa algunos fotogramas con `preview.py` antes de seguir.
5. `python3 publicar.py semanas/X.py` → copia los archivos a `/redes/X/` y crea `out/X/plan.json`.
6. Commit y push a `main`. Espera a que GitHub Pages publique y comprueba que un archivo de
   `https://devuelto.app/redes/X/` responde.
7. Programa cada entrada de `plan.json` con `createScheduledPost` (blogId, date, info en JSON).
   TikTok exige `tiktokData.title` también en los vídeos (ya lo pone `publicar.py`).
8. Añade los temas nuevos a `temas.md`.

Dependencias: Python 3 con numpy, Playwright (Chromium), Pillow y ffmpeg; fuentes Lora e Inter.
