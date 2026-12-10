# Contenido de los carruseles 14 – 20 dic 2026 (Agencia JS)
def V(n, title, text, tip, label='Truco'):
    return (f'<div class="num">{n}</div><h2>{title}</h2><p>{text}</p>'
            f'<div class="fix"><b>{label}</b><span>{tip}</span></div>', {})

def BLOCK(label, title, items):
    checks = ''.join(f'<div class="check"><i>✓</i><span>{t}</span></div>' for t in items)
    return (f'<div class="step">{label}</div><h2>{title}</h2>{checks}', {})

def SINO(n, title, no, si):
    return (f'<div class="num" style="font-size:150px">{n}</div><h2 style="font-size:64px">{title}</h2>'
            f'<div class="flag"><i>✖️</i><span><b>Así no</b>{no}</span></div>'
            f'<div class="flag ok"><i>✅</i><span><b>Así sí</b>{si}</span></div>', {})

# Maqueta de web con 5 fallos (juego "encuentra los fallos")
def MOCK(marks=False):
    m = (lambda k, top, left: f'<div style="position:absolute;top:{top}px;left:{left}px;width:64px;height:64px;border-radius:50%;background:#ef4444;color:#fff;font-weight:800;font-size:36px;display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 6px rgba(239,68,68,.3)">{k}</div>') if marks else (lambda *a: '')
    return ('<div style="position:relative;background:#f4f1ea;border-radius:28px;overflow:hidden;color:#333;font-family:Times New Roman,serif;box-shadow:0 20px 50px rgba(0,0,0,.5)">'
            '<div style="background:#ddd;padding:14px 22px;font-family:Inter;font-size:22px;color:#666">⚠️ No seguro · minegocio.com</div>'
            '<div style="padding:30px 36px">'
            '<div style="font-size:52px;font-weight:bold;color:#7a3e9d">Bienvenidos a nuestra web</div>'
            '<div style="font-size:26px;margin-top:10px;color:#999">Horario de verano: 9:00 – 14:00</div>'
            '<div style="height:200px;margin-top:22px;background:repeating-linear-gradient(45deg,#ccc,#ccc 10px,#bbb 10px,#bbb 20px);display:flex;align-items:center;justify-content:center;font-size:30px;color:#555">foto_local_2014.jpg</div>'
            '<div style="font-size:24px;margin-top:20px;line-height:1.4;color:#666">Somos una empresa líder con años de experiencia ofreciendo servicios de calidad a nuestros clientes con la máxima profesionalidad…</div>'
            '<div style="font-size:20px;margin-top:22px;color:#aaa;text-align:right">Contacto: ver página 3 › formulario</div>'
            '<div style="font-size:18px;margin-top:10px;color:#bbb">© 2017 · Todos los derechos reservados</div>'
            '</div>'
            + m(1, -5, 440) + m(2, 135, 400) + m(3, 250, 820) + m(4, 412, 830) + m(5, 498, 485) +
            '</div>')

def TERM(word, plain, example):
    return (f'<div class="step">Diccionario</div><h2 style="font-size:84px">{word}</h2><p style="font-size:44px;line-height:1.4">{plain}</p>'
            f'<div class="fix"><b>Ejemplo</b><span>{example}</span></div>', {})

def MYTH(myth, real):
    return (f'<div class="myth">Mito</div><h2>{myth}</h2>'
            f'<div class="real"><b>Realidad</b><span>{real}</span></div>', {})

def BIO(title, lines, ok):
    cls = 'flag ok' if ok else 'flag'
    ico = '✅' if ok else '✖️'
    lab = 'Después' if ok else 'Antes'
    body = '<br>'.join(lines)
    return (f'<div class="step">{lab}</div><h2 style="font-size:64px">{title}</h2>'
            f'<div style="background:#111114;border:2px solid rgba(255,255,255,.14);border-radius:32px;padding:40px 44px;margin-top:36px;font-size:36px;line-height:1.5;color:#fafafa">'
            f'<div style="display:flex;align-items:center;gap:22px;margin-bottom:22px"><div style="width:96px;height:96px;border-radius:50%;background:linear-gradient(135deg,#3a9bff,#e8c766)"></div><b style="font-size:38px">tunegocio</b></div>{body}</div>'
            f'<div class="{cls}" style="margin-top:30px"><i>{ico}</i><span style="font-size:32px">{"Se entiende qué haces, dónde y cómo escribirte." if ok else "No dice qué haces ni cómo contactar."}</span></div>', {})

def VS(a, b):
    return f'<div class="pair"><div><b>A</b>{a}</div><em>o</em><div class="b"><b>B</b>{b}</div></div>'

def FAQ(q, a):
    return (f'<div class="step">Nos preguntáis</div><h2 style="font-size:68px">{q}</h2>'
            f'<div class="real"><b>Respuesta</b><span>{a}</span></div>', {})

def TPL(title, text):
    return (f'<div class="step">{title}</div>'
            f'<div style="background:#0b141a;border:2px solid rgba(255,255,255,.1);border-radius:36px;padding:40px;margin-top:10px">'
            f'<div style="color:#8a8a93;font-size:26px;margin-bottom:22px">Mensaje de ausencia · WhatsApp Business</div>'
            f'<div style="background:#005c4b;color:#fff;border-radius:30px 30px 30px 8px;padding:30px 34px;font-size:36px;line-height:1.4">{text}</div></div>')

def TYPE(emoji, name, quote, fix):
    return (f'<div class="emoji">{emoji}</div><h2>{name}</h2><p style="font-size:44px;color:#fafafa">{quote}</p>'
            f'<div class="fix"><b>Solución</b><span>{fix}</span></div>', {})


def POLL(q, opts):
    o = ''.join(f'<div class="opt" style="padding:22px 34px;margin-top:20px;font-size:36px"><b style="width:64px;height:64px">{k}</b><span>{t}</span></div>' for k, t in opts)
    return (f'<div class="tag" style="margin-bottom:30px">Encuesta rápida 🗳️</div><h1 style="font-size:74px">{q}</h1><div style="margin-top:10px">{o}</div>'
            f'<p class="small" style="font-size:30px">Responde con la letra en comentarios 👇</p>', {})

def ANS(k, title, tip):
    return (f'<div class="step">Si has respondido {k}</div><h2>{title}</h2>'
            f'<div class="fix"><b>Consejo</b><span>{tip}</span></div>', {})

POSTS = [
 ('2026-12-14-diccionario-web', [
   ('<div class="tag">Diccionario sin tecnicismos 📖</div><h1>5 palabras de webs <span class="g">explicadas en cristiano</span></h1><p style="margin-top:44px">Para que nadie te hable en chino cuando hagas tu web. Desliza 👉</p>', {}),
   TERM('Dominio', 'La dirección de tu web. Lo que la gente escribe para encontrarte.', '«tunegocio.com». Se renueva cada año: apunta la fecha.'),
   TERM('Hosting', 'El «local» donde vive tu web en internet. Sin él, la web no abre.', 'Si el hosting falla, tu web se cae aunque esté bien hecha.'),
   TERM('Candado (SSL)', 'El candado junto a la dirección. Indica que la conexión es segura.', 'Sin candado, el navegador avisa de «No seguro» y asusta al cliente.'),
   TERM('SEO local', 'Todo lo que ayuda a que te encuentren cuando buscan lo tuyo cerca.', 'Ficha de Google cuidada, web clara y opiniones respondidas.'),
   TERM('Responsive', 'Que la web se adapta y se lee bien en el móvil, sin hacer zoom.', 'Abre tu web en el móvil: si tienes que pellizcar la pantalla, no lo es.'),
   (cta('¿Alguna palabra <span class="g">más</span> que te suene a chino?', 'Pregúntanos en comentarios y te la explicamos sin tecnicismos.', 'Pregunta 👇'), {}),
 ]),
 ('2026-12-16-checklist-fin-de-ano', [
   ('<div class="tag">Checklist de fin de año ✅</div><h1>Antes del 31, <span class="g">revisa esto</span> en tu negocio</h1><p style="margin-top:44px">7 cosas rápidas para empezar 2027 sin sustos. Guárdalo 🔖</p>', {}),
   BLOCK('En Google', 'Tu ficha', ['Horario especial de festivos (24, 25, 31 y 1)', 'Fotos de este año, no de hace cinco', 'Opiniones pendientes de responder']),
   BLOCK('En tu web', 'Lo que ve el cliente', ['Precios y servicios actualizados para 2027', 'Teléfono y WhatsApp que se pulsan desde el móvil']),
   BLOCK('Por dentro', 'Lo que no se ve', ['¿Cuándo caduca tu dominio? Mira la fecha de renovación', 'Copia de seguridad de la web, de las fotos y de los datos de clientes']),
   (cta('¿Cuántas <span class="g">has marcado</span>?', 'Si te faltan varias, te ayudamos a dejarlo todo listo antes de Reyes.', 'Escríbenos 👇'), {}),
 ]),
 ('2026-12-18-encuesta-clientes', [
   POLL('¿Por dónde te llegan <span class="g">más clientes</span>?', [('A', 'Boca a boca'), ('B', 'Me buscan en Google o Google Maps'), ('C', 'Por Instagram, TikTok o Facebook'), ('D', 'Pasan por delante y entran')]),
   ANS('A', 'Boca a boca', 'Pónselo fácil a quien te recomienda: un enlace corto a tu web o a tu WhatsApp que pueda reenviar.'),
   ANS('B', 'Google o Maps', 'Cuida la ficha: horario al día, fotos reales y responder a todas las opiniones.'),
   ANS('C', 'Redes sociales', 'Pon en la bio qué haces y un enlace a tu web o WhatsApp. Que no tengan que preguntar.'),
   ANS('D', 'Pasan por delante', 'Que el escaparate lleve a algo: un QR a tu carta o catálogo, o a tu ficha de Google.'),
   (cta('¿Cuál es <span class="g">la tuya</span>?', 'Responde A, B, C o D en comentarios y te damos una idea para tu caso.', 'Comenta 👇'), {}),
 ]),
 ('2026-12-19-regalo-ultima-hora', [
   ('<div class="tag">Último finde antes de Navidad 🎄</div><h1>Tus clientes buscan <span class="g">regalo de última hora</span></h1><p style="margin-top:44px">4 ideas para que te elijan a ti. Desliza 👉</p>', {}),
   V(1, 'Tarjeta o bono regalo', 'Un servicio o un importe para regalar. Sirve para casi cualquier negocio.', 'Anúncialo en tu web, en Google y en el mostrador.', 'Idea'),
   V(2, 'Horario de estos días, a la vista', 'Quien compra a última hora mira primero si estás abierto.', 'Ponlo en tu ficha de Google como horario especial.', 'Idea'),
   V(3, 'Reserva por WhatsApp', '«¿Me lo guardas y lo recojo mañana?»', 'Un botón de WhatsApp en tu web hace ese mensaje en un toque.', 'Idea'),
   V(4, 'Enséñalo envuelto', 'Una foto o un vídeo corto del regalo listo ayuda a decidir.', 'Súbelo a tus redes y a tu ficha de Google.', 'Idea'),
   (cta('¿Vendes <span class="g">tarjetas regalo</span>?', 'Cuéntanos tu negocio y te decimos cómo ofrecerlas en tu web.', 'Escríbenos 👇'), {}),
 ]),
 ('2026-12-20-mitos-resenas', [
   ('<div class="tag">Mitos y realidades 🕵️</div><h1>4 mitos sobre <span class="g">las opiniones de Google</span></h1><p style="margin-top:44px">¿Cuántos te creías? Desliza 👉</p>', {}),
   MYTH('«Pedir una opinión queda mal»', 'Pedirla con naturalidad y sin presión es normal. Mucha gente opina si se lo pones fácil.'),
   MYTH('«Las malas opiniones, mejor ignorarlas»', 'Responder con educación y dando una solución dice mucho de tu negocio a quien lo lee después.'),
   MYTH('«Comprar opiniones es un atajo»', 'Las opiniones falsas van contra las normas de Google y te juegas la ficha. No merece la pena.'),
   MYTH('«Con una tarjeta NFC llueven 5 estrellas»', 'La tarjeta solo hace que opinar sea un toque. Cada cliente opina lo que quiere: lo que cuenta es tu servicio.'),
   (cta('¿Cuál te <span class="g">creías</span>?', 'Te ayudamos a pedir opiniones de forma honesta y sencilla.', 'Comenta 👇'), {}),
 ]),
]
