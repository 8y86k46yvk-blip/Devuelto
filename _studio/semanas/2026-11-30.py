# Contenido de Devuelto · semana del 30 de noviembre al 6 de diciembre de 2026
# [[texto]] = texto en verde. Datos legales comprobados el 27/11/2026:
# LAU (Ley 29/1994), texto consolidado del BOE + KPMG (alerta legal, oct. 2026), ECIJA (23/11/2026) y OCU (19/10/2026):
# art. 9.3 (necesidad del arrendador persona física: tras el primer año, constar en el contrato, para sí, familiares
# de primer grado o cónyuge en separación/divorcio; preaviso 2 meses; si en 3 meses no la ocupa, en 30 días el
# inquilino elige reposición o 1 mensualidad por año que faltara hasta 5), art. 10.1 (redacción del RDL 29/2026:
# preaviso 4 meses el arrendador y 2 el arrendatario; prórroga anual hasta 3 años). El RDL 28/2026 (preaviso de 6
# meses) quedó derogado por la Diputación Permanente el 12/11/2026 (INAP; BOE 13/11/2026). Art. 14 (subrogación del
# comprador los 5 primeros años, 7 si persona jurídica), art. 22 (obras de mejora: aviso escrito 3 meses con
# naturaleza, comienzo, duración y coste; desistir en 1 mes salvo afectación irrelevante; reducción de renta e
# indemnización de gastos), art. 25 (tanteo 30 días naturales; retracto; RDL 29/2026: no puede pactarse la renuncia
# en contratos nuevos), art. 36.1, 36.2 (sin actualización 5/7 años; después, en cada prórroga, hasta una
# mensualidad de la renta vigente), 36.4 (1 mes; interés legal), 36.5, 37 (formalización por escrito), DA 3.ª
# (depósito de fianzas que pueden exigir las CC. AA.). Ley 12/2023 (honorarios a cargo del propietario desde el
# 26/05/2023). Interés legal del dinero 2026: 3,25 % (PGE prorrogados; OCU, 21/04/2026). Padrón: Resolución de
# 17/02/2020 del INE y la DGCAL (BOE 02/05/2020), apdo. 2.3: contrato de arrendamiento + último recibo como título.
# Noticia: Informe de Vivienda Asequible de Atlas Real Estate Analytics (Infobae, 26/11/2026): 78 % de los hogares
# que alquilan a precio de mercado (2.635.328) no podrían pagar un contrato nuevo en su zona (umbral 30 % de la
# renta); renta media actual 642 €, oferta en la misma zona 1.064 €; datos de octubre de 2026.
# Rendimiento (Metricool, 16-26/11): más peso a pasos, checklist, ejemplos de cálculo y noticia; ganchos en pregunta;
# fianza y derechos por delante de honorarios; sin mito/realidad en vídeo.
# Ganchos rehechos el 27/11/2026 (orden de Adrian): pregunta directa al inquilino, sin dar la respuesta en el hook,
# y pregunta final para que comenten (ver «Gancho y arranque» en README.md).

AVISO = "Información general, no es asesoramiento jurídico."
TAGS_F = "#fianza #alquiler #inquilinos #vivienda #derechosdelinquilino"
TAGS_A = "#alquiler #inmobiliaria #inquilinos #leydevivienda #vivienda"
TAGS_D = "#alquiler #inquilinos #vivienda #derechosdelinquilino #leydevivienda"
CTA_F = "→ Calcula cuánto te deben en devuelto.app (enlace en el perfil)"
CTA_A = "→ Calcula cuánto puedes recuperar en devuelto.app (enlace en el perfil)"
CTA_G = "→ Y si algún día no te devuelven la fianza, calcula cuánto te deben en devuelto.app (enlace en el perfil)"

def cap(body, cta, tags):
    return f"{body}\n\n{cta}\n\n{AVISO}\n{tags}"

POSTS = [
# ───────────── LUNES 30 ─────────────
{"id": "v01", "tipo": "video", "fecha": "2026-11-30T10:00:00", "cta": "guardar", "musica": 0,
 "escenas": [
  {"t": "hook", "kicker": "Fin de contrato", "texto": "¿Sabes con cuánta [[antelación]] tienes que avisar si te vas?"},
  {"t": "numero", "num": "2 meses", "sub": "de antelación, como mínimo, tienes que avisar tú si no quieres renovar."},
  {"t": "numero", "num": "4 meses", "sub": "de antelación necesita tu casero si es él quien no quiere renovar."},
  {"t": "texto", "titulo": "¿Nadie avisa?", "cuerpo": "Cumplidos los 5 años (7 si el casero es una empresa), el contrato se prorroga año a año, hasta 3 años más."},
  {"t": "texto", "titulo": "Hazlo [[por escrito]].", "cuerpo": "Con fecha y de forma que quede prueba de que lo recibió. ¿Tú lo sabías?"},
 ],
 "texto": cap("¿Sabes con cuánta antelación tienes que avisar si no vas a renovar tu alquiler?\n\nUna vez cumplidos los 5 años de contrato (7 si el casero es una empresa), tú tienes que avisar con al menos 2 meses de antelación, y tu casero, con 4. Si ninguno avisa, el contrato se prorroga por años, hasta 3 años más. Lo dice el artículo 10.1 de la Ley de Arrendamientos Urbanos.\n\nHazlo siempre por escrito y guarda una copia.\n\n¿Tú lo sabías? Sí o no en comentarios.", CTA_G, TAGS_D)},

{"id": "c01", "tipo": "carrusel", "fecha": "2026-11-30T13:00:00", "cta": "guardar",
 "titulo_tiktok": "¿Te sabes los plazos del fin de tu contrato de alquiler?",
 "slides": [
  {"t": "portada", "kicker": "Guárdalo", "titulo": "¿Te sabes [[los plazos]] del fin de tu contrato?"},
  {"t": "numero", "num": "5 años", "sub": "es lo mínimo que puedes quedarte, si quieres (7 si el casero es una empresa)."},
  {"t": "numero", "num": "2 meses", "sub": "de antelación tienes que avisar tú si no quieres renovar al acabar esos años."},
  {"t": "numero", "num": "4 meses", "sub": "de antelación tiene que avisar tu casero si no quiere renovar."},
  {"t": "numero", "num": "3 años", "sub": "más, de uno en uno, se prorroga el contrato si nadie avisa."},
  {"t": "numero", "num": "1 mes", "sub": "tiene tu casero para devolverte la fianza desde que entregas las llaves."},
  {"t": "numero", "num": "5 años", "sub": "tienes para reclamar la fianza si no te la devuelven."},
  {"t": "cta", "variante": "guardar"},
 ],
 "texto": cap("¿Te sabes los plazos del final de tu contrato de alquiler?\n\nLos plazos que marcan el final de un alquiler de vivienda habitual, según la Ley de Arrendamientos Urbanos.\n\nGuárdalo para cuando te toque renovar o irte, y compártelo con quien viva de alquiler.\n\n¿Cuál no sabías? Cuéntalo en comentarios.", CTA_G, TAGS_D)},

{"id": "v02", "tipo": "video", "fecha": "2026-11-30T18:00:00", "cta": "guardar", "musica": 1,
 "escenas": [
  {"t": "hook", "kicker": "Frases de casero", "texto": "«Necesito el piso para mi hijo.» [[¿Te tienes que ir?]]"},
  {"t": "texto", "titulo": "Solo si [[lo dice tu contrato]].", "cuerpo": "La necesidad tiene que constar por escrito desde la firma. Y el casero tiene que ser una persona, no una empresa."},
  {"t": "texto", "titulo": "Y con condiciones.", "cuerpo": "Tiene que haber pasado el primer año y te lo tiene que avisar con al menos 2 meses de antelación."},
  {"t": "texto", "titulo": "¿Y si luego [[no lo ocupa]]?", "cuerpo": "Si en 3 meses no se instala, puedes elegir: volver al piso o una indemnización. ¿A ti te lo han dicho?"},
 ],
 "texto": cap("«Necesito el piso para mi hijo.» ¿Te tienes que ir? Antes de hacer las maletas, revisa tu contrato.\n\nSegún el artículo 9.3 de la Ley de Arrendamientos Urbanos, tu casero solo puede recuperar la vivienda por necesidad antes de los 5 años si es una persona física, ha pasado el primer año, la necesidad consta expresamente en el contrato y te avisa con al menos 2 meses de antelación.\n\nSi en los 3 meses siguientes no la ocupa, tienes 30 días para elegir entre volver al piso o una indemnización de una mensualidad por cada año que quedara hasta los 5.\n\n¿A ti te lo han dicho alguna vez? Cuéntalo en comentarios.", CTA_G, TAGS_D)},

# ───────────── MARTES 1 ─────────────
{"id": "v03", "tipo": "video", "fecha": "2026-12-01T10:00:00", "cta": "fianza", "musica": 2,
 "escenas": [
  {"t": "hook", "kicker": "Checklist", "texto": "¿Vives de alquiler? ¿Guardas ya estas [[6 cosas?]]"},
  {"t": "lista", "titulo": "Los papeles:", "items": ["El contrato, firmado por los dos", "El recibo de la fianza", "El justificante de cada pago"]},
  {"t": "lista", "titulo": "Y las pruebas:", "items": ["Fotos del piso al entrar, con fecha", "Tus avisos al casero, por escrito", "Las facturas de lo que arregles tú"]},
  {"t": "texto", "titulo": "Si un día reclamas, [[ya lo tienes]].", "cuerpo": "Sin pruebas, es tu palabra contra la suya."},
 ],
 "texto": cap("¿Vives de alquiler? ¿Guardas ya estas 6 cosas?\n\nLo que guardes mientras vives de alquiler es lo que te servirá si un día tienes que reclamar.\n\n✓ El contrato firmado por los dos\n✓ El recibo de la fianza\n✓ El justificante de cada pago de la renta\n✓ Fotos del piso al entrar, con fecha\n✓ Tus avisos al casero, por escrito\n✓ Las facturas de lo que arregles tú\n\nGuárdalo todo en una carpeta y también en el móvil.\n\n¿Cuál te falta a ti? Cuéntalo en comentarios.", CTA_F, TAGS_F)},

{"id": "c02", "tipo": "carrusel", "fecha": "2026-12-01T13:00:00", "cta": "guardar",
 "titulo_tiktok": "¿Venden el piso en el que vives de alquiler? 5 cosas que debes saber",
 "slides": [
  {"t": "portada", "kicker": "Tus derechos", "titulo": "¿Venden tu piso? ¿Sabes estas [[5 cosas]]?"},
  {"t": "texto", "etiqueta": "Tu contrato", "titulo": "Sigue igual", "cuerpo": "El comprador ocupa el lugar de tu casero durante los 5 primeros años del contrato (7 si el casero era una empresa)."},
  {"t": "texto", "etiqueta": "Preferencia", "titulo": "Te lo tienen que ofrecer", "cuerpo": "Antes de vender, te tienen que notificar el precio y las condiciones. Tienes 30 días naturales para comprarlo tú."},
  {"t": "texto", "etiqueta": "Si no te avisan", "titulo": "Derecho de retracto", "cuerpo": "Si venden sin avisarte o por menos de lo que te dijeron, puedes comprarlo en lugar del comprador."},
  {"t": "texto", "etiqueta": "Contratos nuevos", "titulo": "Sin renuncia", "cuerpo": "Desde el 8 de octubre de 2026, no se puede pactar en el contrato que renuncias a estos derechos."},
  {"t": "texto", "etiqueta": "Consejo", "titulo": "Todo, por escrito", "cuerpo": "Guarda cualquier comunicación sobre la venta y anota la fecha en que la recibiste."},
  {"t": "cta", "variante": "guardar"},
 ],
 "texto": cap("¿Venden el piso en el que vives de alquiler? ¿Sabes estas 5 cosas?\n\nSi tu casero vende la vivienda que alquilas, tu contrato no se acaba y tienes derecho a comprarla antes que nadie, al mismo precio y en las mismas condiciones. Lo dicen los artículos 14 y 25 de la Ley de Arrendamientos Urbanos.\n\nGuárdalo y compártelo con quien viva de alquiler.\n\n¿Lo sabías? Sí o no en comentarios.", CTA_G, TAGS_D)},

{"id": "v04", "tipo": "video", "fecha": "2026-12-01T18:00:00", "cta": "guardar", "musica": 0,
 "escenas": [
  {"t": "hook", "kicker": "Tus derechos", "texto": "¿Tu casero vende? ¿Sabes [[qué pasa con tu contrato?]]"},
  {"t": "ley", "ref": "Art. 14 · Ley de Arrendamientos Urbanos", "texto": "…quedará subrogado en los derechos y obligaciones del arrendador durante los cinco primeros años de vigencia del contrato, o siete años si el arrendador anterior fuese persona jurídica…"},
  {"t": "texto", "titulo": "Traducido: [[tu contrato sigue]].", "cuerpo": "Con el mismo precio y las mismas condiciones. Solo cambia a quién le pagas."},
  {"t": "texto", "titulo": "Y antes, [[te lo tienen que ofrecer]].", "cuerpo": "Tienes 30 días naturales para comprarlo tú, al mismo precio y en las mismas condiciones. ¿Lo sabías?"},
 ],
 "texto": cap("¿Tu casero vende el piso? ¿Sabes qué pasa con tu contrato?\n\nQue tu casero venda el piso no significa que tengas que irte.\n\nSegún el artículo 14 de la Ley de Arrendamientos Urbanos, el comprador ocupa el lugar del casero durante los 5 primeros años del contrato (7 si el casero era una empresa). Tu contrato sigue con las mismas condiciones.\n\nY antes de venderlo te lo tienen que ofrecer: tienes 30 días naturales para comprarlo al mismo precio y en las mismas condiciones.\n\n¿Lo sabías? Sí o no en comentarios.", CTA_G, TAGS_D)},

# ───────────── MIÉRCOLES 2 ─────────────
{"id": "v05", "tipo": "video", "fecha": "2026-12-02T10:00:00", "cta": "fianza", "musica": 1,
 "escenas": [
  {"t": "hook", "kicker": "Fianza", "texto": "¿Sabes [[dónde está]] tu fianza ahora mismo?"},
  {"t": "texto", "titulo": "No siempre en la cuenta [[de tu casero]].", "cuerpo": "La ley permite a las comunidades autónomas obligarle a depositarla en un organismo público mientras dura el contrato."},
  {"t": "paso", "n": "1", "titulo": "Pregunta a tu casero", "cuerpo": "Si la ha depositado y dónde. Pídele el justificante."},
  {"t": "paso", "n": "2", "titulo": "Consulta a tu comunidad", "cuerpo": "El organismo de vivienda de tu comunidad autónoma te dirá cómo funciona allí."},
  {"t": "texto", "titulo": "¿Y si no la depositó?", "cuerpo": "Tu derecho a recuperarla no cambia: tiene un mes para devolvértela desde que entregas las llaves."},
 ],
 "texto": cap("¿Sabes dónde está tu fianza ahora mismo?\n\nLa fianza de tu alquiler no siempre se queda en la cuenta de tu casero.\n\nLa Ley de Arrendamientos Urbanos permite a las comunidades autónomas obligar a depositarla en un organismo público mientras dura el contrato, y muchas lo exigen. Pregunta a tu casero dónde está y consulta el organismo de vivienda de tu comunidad.\n\nY si no la depositó, tu derecho a recuperarla al irte es el mismo.\n\n¿Tú sabías dónde estaba la tuya? Cuéntalo en comentarios.", CTA_F, TAGS_F)},

{"id": "c03", "tipo": "carrusel", "fecha": "2026-12-02T13:00:00", "cta": "fianza",
 "titulo_tiktok": "¿Sabes qué 7 cosas no puede hacer tu casero?",
 "slides": [
  {"t": "portada", "kicker": "Guárdalo", "titulo": "¿Sabes qué 7 cosas tu casero [[no puede hacer]]?"},
  {"t": "texto", "etiqueta": "No puede", "titulo": "Entrar sin tu permiso", "cuerpo": "Mientras vives ahí es tu domicilio, y la Constitución dice que el domicilio es inviolable."},
  {"t": "texto", "etiqueta": "No puede", "titulo": "Cobrarte los honorarios", "cuerpo": "En el alquiler de vivienda habitual, los gastos de la inmobiliaria los paga el propietario."},
  {"t": "texto", "etiqueta": "No puede", "titulo": "Exigirte un seguro de impago", "cuerpo": "Desde el 8 de octubre de 2026, la ley lo prohíbe en todos los casos."},
  {"t": "texto", "etiqueta": "No puede", "titulo": "Pedirte más de 2 meses de garantía", "cuerpo": "Además de la fianza. Y uno como máximo, si el alquiler es temporal."},
  {"t": "texto", "etiqueta": "No puede", "titulo": "Subirte más de un 2 % al año", "cuerpo": "Hasta el 31 de diciembre de 2027, si no hay un nuevo acuerdo entre los dos."},
  {"t": "texto", "etiqueta": "No puede", "titulo": "Negarse a ponerlo por escrito", "cuerpo": "Cualquiera de las dos partes puede exigir que el contrato se formalice por escrito."},
  {"t": "texto", "etiqueta": "No puede", "titulo": "Quedarse la fianza sin más", "cuerpo": "Tiene un mes desde que entregas las llaves. Y si te descuenta algo, lo tiene que justificar."},
  {"t": "cta", "variante": "fianza"},
 ],
 "texto": cap("¿Sabes qué siete cosas no puede hacer tu casero, según la ley?\n\nGuárdalo y compártelo con quien viva de alquiler. Algunos cambios del Real Decreto-ley 29/2026 dependen de cuándo firmaste tu contrato.\n\n¿Cuál te ha pasado a ti? Cuéntalo en comentarios.", CTA_F, TAGS_D)},

{"id": "v06", "tipo": "video", "fecha": "2026-12-02T18:00:00", "cta": "agencia", "musica": 2,
 "escenas": [
  {"t": "hook", "kicker": "Haz la cuenta", "texto": "¿La agencia te cobró [[el 10 % de un año?]]"},
  {"t": "numero", "num": "9.000 €", "sub": "suma un año de alquiler a 750 € al mes."},
  {"t": "numero", "num": "900 €", "sub": "es el 10 % que te cobró la agencia. Y aún falta el IVA."},
  {"t": "numero", "num": "1.089 €", "sub": "con el 21 % de IVA. Eso es lo que pagaste."},
  {"t": "texto", "titulo": "Desde mayo de 2023, [[no te tocaba]].", "cuerpo": "En el alquiler de vivienda habitual, los gastos de la inmobiliaria los paga el propietario. Puedes reclamarlos."},
 ],
 "texto": cap("¿La agencia te cobró el 10 % de un año de alquiler, más IVA? Haz la cuenta.\n\nEjemplo: con un alquiler de 750 € al mes, son 9.000 € al año. El 10 % son 900 €, y con el 21 % de IVA, 1.089 €.\n\nSi lo pagaste al alquilar tu vivienda habitual desde el 26 de mayo de 2023, ese dinero lo tenía que pagar el propietario. Puedes reclamarlo.\n\n¿Cuánto te cobraron a ti? Cuéntalo en comentarios.", CTA_A, TAGS_A)},

# ───────────── JUEVES 3 ─────────────
{"id": "v07", "tipo": "video", "fecha": "2026-12-03T10:00:00", "cta": "fianza", "musica": 0,
 "escenas": [
  {"t": "hook", "kicker": "Fianza", "texto": "¿Te pueden pedir [[más fianza]] al renovar?"},
  {"t": "numero", "num": "5 años", "sub": "los primeros del contrato (7 si el casero es una empresa): mientras tanto, la fianza no se actualiza."},
  {"t": "texto", "titulo": "Después, [[en cada prórroga]],", "cuerpo": "tu casero puede pedir que se iguale a un mes de la renta de ese momento. Y tú, que baje si la renta ha bajado."},
  {"t": "texto", "titulo": "Imagina: [[800 € de fianza]].", "cuerpo": "Si en la prórroga tu renta es de 850 €, te pueden pedir 50 € más. Ni un euro más."},
 ],
 "texto": cap("¿Te pueden pedir más fianza al renovar el alquiler?\n\nDurante los 5 primeros años del contrato (7 si el casero es una empresa), la fianza no se actualiza.\n\nA partir de ahí, en cada prórroga, tu casero puede pedir que se iguale a una mensualidad de la renta que pagues en ese momento. Y si la renta ha bajado, puedes pedir tú que la fianza baje. Lo dice el artículo 36.2 de la Ley de Arrendamientos Urbanos.\n\nEjemplo: fianza de 800 € y renta de 850 € en la prórroga: como mucho, 50 € más.\n\n¿Te lo han pedido a ti? Cuéntalo en comentarios.", CTA_F, TAGS_F)},

{"id": "c04", "tipo": "carrusel", "fecha": "2026-12-03T13:00:00", "cta": "fianza",
 "titulo_tiktok": "¿Sabes qué pasa con tu fianza de principio a fin? 5 pasos",
 "slides": [
  {"t": "portada", "kicker": "Paso a paso", "titulo": "¿Sabes qué pasa con tu fianza [[de principio a fin]]?"},
  {"t": "paso", "n": "1", "titulo": "Al firmar", "cuerpo": "Un mes de renta en metálico. Pide siempre el recibo."},
  {"t": "paso", "n": "2", "titulo": "Mientras vives ahí", "cuerpo": "En muchas comunidades se deposita en un organismo público. Los 5 primeros años (7 si es una empresa) no cambia."},
  {"t": "paso", "n": "3", "titulo": "Al irte", "cuerpo": "Entrega las llaves con justificante y firmad un documento con el estado del piso."},
  {"t": "paso", "n": "4", "titulo": "El plazo", "cuerpo": "Tu casero tiene un mes para devolvértela. Después, lo que te deba genera intereses."},
  {"t": "paso", "n": "5", "titulo": "Si no te la devuelve", "cuerpo": "Reclámala por burofax. Tienes 5 años para hacerlo."},
  {"t": "cta", "variante": "burofax"},
 ],
 "texto": cap("¿Sabes qué pasa con tu fianza desde que la pagas hasta que la recuperas? Te lo contamos en 5 pasos.\n\nGuárdalo para cuando dejes el piso.\n\n¿En qué paso estás tú? Cuéntalo en comentarios.", CTA_F, TAGS_F)},

{"id": "v08", "tipo": "video", "fecha": "2026-12-03T18:00:00", "cta": "guardar", "musica": 1,
 "escenas": [
  {"t": "hook", "kicker": "Noticia", "texto": "¿Podrías pagar [[tu propio alquiler]] si te mudaras hoy?"},
  {"t": "numero", "num": "78 %", "sub": "de los hogares que alquilan a precio de mercado no podrían pagar un contrato nuevo en su zona, según Atlas Real Estate Analytics."},
  {"t": "numero", "num": "642 €", "sub": "es la renta media que pagan ahora. Lo que se pide hoy en esas mismas zonas: 1.064 €."},
  {"t": "texto", "titulo": "Antes de mudarte, [[revisa tu contrato]].", "cuerpo": "Prórrogas, preavisos y subidas: saber lo que dice puede ahorrarte dinero. ¿Y tú, podrías?"},
 ],
 "texto": cap("¿Podrías pagar tu propio alquiler si te mudaras hoy?\n\nOcho de cada diez hogares que viven de alquiler a precio de mercado no podrían pagar hoy un contrato nuevo en su zona sin dedicarle más del 30 % de sus ingresos. Lo dice el Informe de Vivienda Asequible de Atlas Real Estate Analytics, con datos de octubre de 2026.\n\nLa renta media que pagan ahora es de 642 € al mes; lo que se pide hoy en esas mismas zonas, 1.064 €.\n\nAntes de mudarte, revisa qué dice tu contrato sobre prórrogas y preavisos.\n\n¿Y tú, podrías? Cuéntalo en comentarios.", CTA_G, TAGS_D)},

# ───────────── VIERNES 4 ─────────────
{"id": "v09", "tipo": "video", "fecha": "2026-12-04T10:00:00", "cta": "burofax", "musica": 2,
 "escenas": [
  {"t": "hook", "kicker": "Paso a paso", "texto": "¿Te devolvieron la fianza [[a medias]] y sin explicaciones?"},
  {"t": "paso", "n": "1", "titulo": "Pide el detalle por escrito", "cuerpo": "Qué te ha descontado y por qué, con facturas o presupuestos."},
  {"t": "paso", "n": "2", "titulo": "Compáralo con tus pruebas", "cuerpo": "Las fotos de la entrada y de la salida, y el documento del estado del piso si lo firmasteis."},
  {"t": "paso", "n": "3", "titulo": "Reclama lo que falte", "cuerpo": "Por burofax, con el importe exacto de lo que no esté justificado y tu IBAN."},
 ],
 "texto": cap("¿Te devolvieron la fianza a medias y sin explicaciones?\n\nSi tu casero te ha devuelto solo una parte de la fianza y no te explica por qué:\n\n1. Pídele por escrito el detalle de cada descuento, con facturas o presupuestos.\n2. Compáralo con tus fotos de la entrada y de la salida.\n3. Reclama por burofax lo que no esté justificado, con el importe exacto y tu IBAN.\n\nOjo: el desgaste normal por el uso no es un daño.\n\n¿Te ha pasado? Cuéntalo en comentarios.", CTA_F, TAGS_F)},

{"id": "c05", "tipo": "carrusel", "fecha": "2026-12-04T13:00:00", "cta": "agencia",
 "titulo_tiktok": "¿Cuánto pagaste de verdad por un mes de agencia con IVA?",
 "slides": [
  {"t": "portada", "kicker": "Haz la cuenta", "titulo": "¿Cuánto pagaste [[de verdad]] por un mes de agencia?"},
  {"t": "numero", "num": "847 €", "sub": "con un alquiler de 700 €: un mes de agencia más el 21 % de IVA."},
  {"t": "numero", "num": "968 €", "sub": "con un alquiler de 800 €."},
  {"t": "numero", "num": "1.331 €", "sub": "con un alquiler de 1.100 €."},
  {"t": "texto", "etiqueta": "Desde mayo de 2023", "titulo": "No te tocaba pagarlo", "cuerpo": "En el alquiler de vivienda habitual, los gastos de gestión inmobiliaria los paga el propietario."},
  {"t": "texto", "etiqueta": "Qué hacer", "titulo": "Puedes reclamarlo", "cuerpo": "Guarda el contrato y el justificante de lo que pagaste a la inmobiliaria."},
  {"t": "cta", "variante": "agencia"},
 ],
 "texto": cap("¿Cuánto pagaste de verdad por un mes de agencia con IVA? Tres ejemplos.\n\nSi lo pagaste al alquilar tu vivienda habitual desde el 26 de mayo de 2023, ese dinero lo tenía que pagar el propietario. Puedes reclamarlo.\n\n¿Cuánto te cobraron a ti? Cuéntalo en comentarios.", CTA_A, TAGS_A)},

{"id": "v10", "tipo": "video", "fecha": "2026-12-04T18:00:00", "cta": "guardar", "musica": 0,
 "escenas": [
  {"t": "hook", "kicker": "Frases de casero", "texto": "¿Tu casero te ha dicho [[alguna de estas?]]"},
  {"t": "dialogo", "frase": "Aquí no te puedes empadronar.", "respuesta": "Tu contrato de alquiler, con el último recibo, sirve para empadronarte. No necesitas su permiso."},
  {"t": "dialogo", "frase": "El contrato, mejor de palabra.", "respuesta": "Cualquiera de los dos puede exigir que se haga por escrito."},
  {"t": "dialogo", "frase": "Mañana empiezan las obras.", "respuesta": "Si son de mejora, te las tiene que avisar por escrito con 3 meses de antelación. ¿Cuál te han dicho a ti?"},
 ],
 "texto": cap("¿Tu casero te ha dicho alguna de estas frases?\n\n«Aquí no te puedes empadronar», «el contrato, mejor de palabra», «mañana empiezan las obras»…\n\nPara empadronarte, tu contrato de alquiler con el último recibo sirve como título. Cualquiera de las dos partes puede exigir que el contrato se haga por escrito (art. 37 LAU). Y las obras de mejora se tienen que avisar por escrito con al menos 3 meses de antelación (art. 22 LAU).\n\n¿Cuál te han dicho a ti? Cuéntalo en comentarios.", CTA_G, TAGS_D)},

# ───────────── SÁBADO 5 ─────────────
{"id": "v11", "tipo": "video", "fecha": "2026-12-05T10:00:00", "cta": "fianza", "musica": 1,
 "escenas": [
  {"t": "hook", "kicker": "Checklist", "texto": "¿Te mudas [[en enero?]] ¿Sabes qué hacer ya en diciembre?"},
  {"t": "lista", "titulo": "Ya:", "items": ["Avisa por escrito de que te vas", "Revisa qué dice tu contrato del preaviso", "Arregla lo que hayas roto tú"]},
  {"t": "lista", "titulo": "El último día:", "items": ["Fotos y vídeo de todo, con fecha", "Foto de los contadores", "Llaves con justificante y tu IBAN por escrito"]},
  {"t": "texto", "titulo": "Así, recuperar la fianza [[es más fácil]].", "cuerpo": "Tu casero tiene un mes desde que le entregas las llaves."},
 ],
 "texto": cap("¿Te mudas en enero? Esto es lo que te conviene hacer ya en diciembre:\n\n✓ Avisa por escrito de que te vas\n✓ Revisa qué dice tu contrato del preaviso\n✓ Arregla lo que hayas roto tú\n\nY el último día:\n✓ Fotos y vídeo de todo, con fecha\n✓ Foto de los contadores\n✓ Entrega las llaves con justificante y deja tu IBAN por escrito\n\n¿Qué te falta de la lista? Cuéntalo en comentarios.", CTA_F, TAGS_F)},

{"id": "c06", "tipo": "carrusel", "fecha": "2026-12-05T13:00:00", "cta": "guardar",
 "titulo_tiktok": "¿Tu casero dice que necesita el piso? Lo que dice la ley",
 "slides": [
  {"t": "portada", "kicker": "Tus derechos", "titulo": "¿Tu casero dice que [[necesita el piso]]?"},
  {"t": "lista", "etiqueta": "Requisitos", "titulo": "Antes de los 5 años, solo si:", "items": ["Lo dice tu contrato desde la firma", "Ha pasado el primer año", "El casero es una persona, no una empresa", "Es para él, sus padres o sus hijos (o su cónyuge tras separarse)"]},
  {"t": "numero", "num": "2 meses", "sub": "de antelación, como mínimo, te lo tiene que avisar."},
  {"t": "texto", "etiqueta": "Después", "titulo": "¿Y si no lo ocupa?", "cuerpo": "Si en 3 meses no se instala, tienes 30 días para elegir: volver al piso o una indemnización."},
  {"t": "numero", "num": "1 mes", "sub": "de renta por cada año que quedara hasta los 5: es esa indemnización."},
  {"t": "cta", "variante": "guardar"},
 ],
 "texto": cap("¿Tu casero dice que necesita el piso? Esto es lo que dice la ley.\n\nTu casero puede recuperar la vivienda antes de los 5 años si la necesita para él o un familiar de primer grado, pero solo si es una persona física, ha pasado el primer año, lo dice expresamente el contrato y te avisa con al menos 2 meses. Lo dice el artículo 9.3 de la Ley de Arrendamientos Urbanos.\n\nGuárdalo por si te pasa.\n\n¿Te lo han dicho alguna vez? Cuéntalo en comentarios.", CTA_G, TAGS_D)},

{"id": "v12", "tipo": "video", "fecha": "2026-12-05T18:00:00", "cta": "guardar", "musica": 2,
 "escenas": [
  {"t": "hook", "kicker": "Tus derechos", "texto": "¿Venden tu piso? ¿Sabes qué [[derecho tienes antes]] que nadie?"},
  {"t": "numero", "num": "30 días", "sub": "naturales tienes para comprarlo al mismo precio y en las mismas condiciones, desde que te notifican la venta."},
  {"t": "texto", "titulo": "¿No te avisaron?", "cuerpo": "Si venden sin avisarte, o por menos de lo que te dijeron, tienes el retracto: comprarlo tú en lugar del comprador."},
  {"t": "texto", "titulo": "Y no se renuncia [[en contratos nuevos]].", "cuerpo": "Desde el 8 de octubre de 2026, el contrato ya no puede decir que renuncias a este derecho. ¿Lo sabías?"},
 ],
 "texto": cap("¿Venden el piso en el que vives? ¿Sabes qué derecho tienes antes que nadie?\n\nSi tu casero quiere vender la vivienda que alquilas, tienes derecho a comprarla antes que nadie, al mismo precio y en las mismas condiciones. Es el derecho de tanteo, y tienes 30 días naturales desde que te lo notifican.\n\nSi la venden sin avisarte o por menos de lo que te dijeron, tienes el derecho de retracto.\n\nDesde el 8 de octubre de 2026, en los contratos nuevos ya no se puede pactar que el inquilino renuncie a estos derechos (art. 25 LAU).\n\n¿Lo sabías? Sí o no en comentarios.", CTA_G, TAGS_D)},

# ───────────── DOMINGO 6 ─────────────
{"id": "v13", "tipo": "video", "fecha": "2026-12-06T10:00:00", "cta": "fianza", "musica": 0,
 "escenas": [
  {"t": "hook", "kicker": "Haz la cuenta", "texto": "Imagina: te devuelven 600 € de 1.000. ¿Cuánto [[te deben?]]"},
  {"t": "numero", "num": "400 €", "sub": "es lo que falta. Si tu casero no justifica el descuento, te lo sigue debiendo."},
  {"t": "numero", "num": "153 días", "sub": "de retraso: desde que acabó su mes de plazo (1 de julio) hasta el 1 de diciembre."},
  {"t": "numero", "num": "405,45 €", "sub": "con el interés legal del dinero de 2026: un 3,25 % anual."},
 ],
 "texto": cap("Imagina: de 1.000 € de fianza solo te devuelven 600. ¿Cuánto te deben?\n\nUn ejemplo: fianza de 1.000 €, llaves entregadas el 1 de junio. El 1 de julio se acaba el plazo de tu casero y solo te ha devuelto 600 €, sin justificar nada.\n\nTe faltan 400 €. A 1 de diciembre, con el interés legal del dinero de 2026 (3,25 %), te debe 405,45 €.\n\nPrueba con tus datos en la calculadora.\n\n¿Te ha pasado algo así? Cuéntalo en comentarios.", CTA_F, TAGS_F)},

{"id": "c07", "tipo": "carrusel", "fecha": "2026-12-06T13:00:00", "cta": "guardar",
 "titulo_tiktok": "¿Tu casero quiere hacer obras de mejora? Tus derechos",
 "slides": [
  {"t": "portada", "kicker": "Tus derechos", "titulo": "¿Tu casero quiere hacer obras? ¿Sabes [[tus derechos]]?"},
  {"t": "texto", "etiqueta": "Aviso", "titulo": "Por escrito y con 3 meses", "cuerpo": "Te tiene que decir qué obra es, cuándo empieza, cuánto dura y cuánto cuesta."},
  {"t": "texto", "etiqueta": "Si no te compensa", "titulo": "Puedes irte", "cuerpo": "Durante el mes siguiente al aviso, salvo que las obras no afecten o afecten poco a tu vivienda."},
  {"t": "texto", "etiqueta": "Si te quedas", "titulo": "Pagas menos", "cuerpo": "La renta baja en proporción a la parte del piso que no puedas usar por las obras."},
  {"t": "texto", "etiqueta": "Además", "titulo": "Te compensan los gastos", "cuerpo": "Los que las obras te obliguen a hacer."},
  {"t": "texto", "etiqueta": "Ojo", "titulo": "No es una reparación", "cuerpo": "Las reparaciones necesarias para vivir en condiciones son otra cosa: las paga el casero."},
  {"t": "cta", "variante": "guardar"},
 ],
 "texto": cap("¿Tu casero quiere hacer obras de mejora en tu piso? ¿Sabes qué derechos tienes?\n\nSi tu casero quiere hacer obras de mejora que no pueden esperar al final del contrato, tienes que aceptarlas, pero con condiciones: te las tiene que avisar por escrito con al menos 3 meses de antelación, durante el mes siguiente puedes irte (salvo que apenas te afecten) y, si te quedas, tienes derecho a pagar menos renta y a que te compensen los gastos. Lo dice el artículo 22 de la Ley de Arrendamientos Urbanos.\n\n¿Te ha pasado? Cuéntalo en comentarios.", CTA_G, TAGS_D)},

{"id": "v14", "tipo": "video", "fecha": "2026-12-06T18:00:00", "cta": "agencia", "musica": 1,
 "escenas": [
  {"t": "hook", "kicker": "Inmobiliarias", "texto": "¿Pagaste honorarios de agencia? ¿Tienes estas [[3 pruebas?]]"},
  {"t": "paso", "n": "1", "titulo": "El contrato de alquiler", "cuerpo": "Con su fecha: firmado desde el 26 de mayo de 2023 y para tu vivienda habitual."},
  {"t": "paso", "n": "2", "titulo": "El justificante del pago", "cuerpo": "La factura, el recibo o la transferencia a la inmobiliaria."},
  {"t": "paso", "n": "3", "titulo": "Lo que te dijeron", "cuerpo": "Correos, mensajes o el anuncio: lo que muestre qué te cobraron y por qué."},
 ],
 "texto": cap("¿Pagaste honorarios de agencia al alquilar? ¿Tienes estas 3 pruebas?\n\nSi pagaste honorarios a una inmobiliaria al alquilar tu vivienda habitual desde el 26 de mayo de 2023, ese dinero lo tenía que pagar el propietario.\n\nPara reclamarlo, reúne:\n1. El contrato de alquiler, con su fecha.\n2. El justificante del pago: factura, recibo o transferencia.\n3. Correos, mensajes o el anuncio del piso.\n\nDa igual cómo llamaran al cobro.\n\n¿Cuál te falta? Cuéntalo en comentarios.", CTA_A, TAGS_A)},
]
