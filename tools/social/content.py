# Contenido de los carruseles 29 dic 2026 – 3 ene 2027 (Agencia JS)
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

def TPL(title, text, head='Mensaje de ausencia · WhatsApp Business'):
    return (f'<div class="step">{title}</div>'
            f'<div style="background:#0b141a;border:2px solid rgba(255,255,255,.1);border-radius:36px;padding:40px;margin-top:10px">'
            f'<div style="color:#8a8a93;font-size:26px;margin-bottom:22px">{head}</div>'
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
 ('2026-12-29-tarta-logros', [
   ('<div class="tag">La tarta de logros 🎂</div><h1>Antes de cerrar el año, <span class="g">celebra lo que sí hiciste</span></h1><p style="margin-top:44px">Las metas grandes están bien, pero los pasos pequeños también cuentan. Pon una vela por cada uno 👉</p>', {}),
   BLOCK('🕯️ Velas 1 y 2', 'Que te encuentren', ['Actualizaste el horario en tu ficha de Google', 'Subiste fotos nuevas del local o de tu trabajo']),
   BLOCK('🕯️ Velas 3 y 4', 'Que te escriban', ['Respondiste las opiniones, también las no tan buenas', 'Pusiste tu WhatsApp fácil de encontrar']),
   BLOCK('🕯️ Velas 5 y 6', 'Que te vean', ['Grabaste tu primer vídeo para redes', 'Te atreviste a enseñar el día a día del negocio']),
   ('<div class="emoji">🎂</div><h2>¿Ninguna vela este año?</h2><p>No pasa nada. Llevar un negocio ya es mucho trabajo.</p><div class="fix"><b>Consejo</b><span>Elige una sola vela para enero y enciéndela. Una es mejor que ninguna.</span></div>', {}),
   (cta('¿Cuántas <span class="g">velas</span> tiene tu tarta?', 'Dínoslo en comentarios. Si quieres encender alguna en enero, te echamos una mano.', 'Comenta 👇'), {}),
 ]),
 ('2026-12-30-nfc-como-funciona', [
   ('<div class="tag">Consejo rápido 💡</div><h1>Tarjeta NFC de reseñas: <span class="g">cómo funciona</span> en 3 pasos</h1><p style="margin-top:44px">Sin apps, sin buscar tu negocio, sin complicaciones. Desliza 👉</p>', {}),
   V('1', 'El cliente acerca el móvil', 'A la tarjeta o al expositor de tu mostrador. No tiene que descargar nada.', 'Si su móvil no lee NFC, puede escanear el código QR de la misma tarjeta.', 'Bueno saber'),
   V('2', 'Se abre tu ficha de Google', 'Directo a la ventana para dejar su opinión, sin tener que buscarte.', 'Cuantos menos pasos, más fácil es animarse a escribir.'),
   V('3', 'Escribe lo que le ha parecido', 'El cliente decide qué contar y cuántas estrellas poner. Opiniones reales.', 'Pídela en el momento: justo cuando sale contento.'),
   MYTH('La tarjeta consigue reseñas de 5 estrellas sola', 'No promete estrellas ni opiniones automáticas. Lo que hace es quitar pasos a quien ya quiere dejar su opinión.'),
   (cta('¿Te imaginas una <span class="g">en tu mostrador</span>?', 'Te enseñamos cómo quedaría con tu logo y tus colores.', 'Escríbenos 👇'), {}),
 ]),
 ('2027-01-01-ficha-antes-despues', [
   ('<div class="tag">Antes / después ✨</div><h1>Tu ficha de Google, <span class="g">lista para 2027</span></h1><p style="margin-top:44px">Es lo primero que ve mucha gente al buscarte. 5 retoques rápidos 👉</p>', {}),
   SINO('1', 'El horario', 'Sigue puesto el horario de verano en pleno enero.', 'Horario actual y los festivos marcados como horario especial.'),
   SINO('2', 'Las fotos', 'Tres fotos borrosas de hace años.', 'Fotos recientes del local, del equipo y de tu trabajo.'),
   SINO('3', 'La descripción', 'Vacía o con «empresa líder con años de experiencia».', 'Qué haces y para quién, en dos líneas claras.'),
   SINO('4', 'Las opiniones', 'Sin responder, ni las buenas ni las malas.', 'Todas respondidas, con educación y en pocos días.'),
   SINO('5', 'El contacto', 'Sin web ni forma rápida de escribirte.', 'Enlace a tu web, teléfono y botón de WhatsApp.'),
   (cta('¿Tu ficha está en <span class="g">antes o después</span>?', 'Si no lo tienes claro, te la revisamos gratis y te decimos qué cambiar.', 'Escríbenos 👇'), {}),
 ]),
 ('2027-01-02-que-necesita-tu-negocio', [
   POLL('¿Qué le pasa más <span class="g">a tu negocio</span>?', [('A', 'Me buscan y no me encuentran'), ('B', 'Me encuentran, pero no me escriben'), ('C', 'Trabajo bien, pero tengo pocas opiniones'), ('D', 'Hago cosas chulas y nadie las ve')]),
   ANS('A', 'Lo tuyo es el SEO local', 'Ficha de Google completa y una web que diga claro qué haces y dónde. Es lo que ayuda a que te encuentren cerca.'),
   ANS('B', 'Lo tuyo es una web más clara', 'Que en 3 segundos se entienda qué ofreces y que escribirte por WhatsApp sea un solo toque.'),
   ANS('C', 'Lo tuyo es facilitar las opiniones', 'Una tarjeta NFC de reseñas en el mostrador quita pasos a los clientes contentos que quieren opinar.'),
   ANS('D', 'Lo tuyo son los vídeos cortos', 'Un vídeo vertical que enseñe tu trabajo y tu día a día, pensado para Reels y TikTok.'),
   (cta('¿Qué letra <span class="g">eres tú</span>?', 'Respóndenos con la letra y te contamos por dónde empezaríamos.', 'Comenta 👇'), {}),
 ]),
 ('2027-01-03-rebajas-web', [
   ('<div class="tag">Checklist 🛍️</div><h1>Después de Reyes llegan las rebajas: <span class="g">¿tu web está lista?</span></h1><p style="margin-top:44px">5 cosas para revisar esta semana. Guárdalo 🔖</p>', {}),
   BLOCK('Paso 1 y 2', 'Que se vea la oferta', ['Un aviso arriba con las fechas y las condiciones claras', 'El precio de antes y el de ahora, bien visibles']),
   BLOCK('Paso 3', 'Que sepan cuándo abres', ['Horario especial actualizado en la web y en tu ficha de Google']),
   BLOCK('Paso 4', 'Que compren tranquilos', ['La política de cambios y devoluciones fácil de encontrar']),
   BLOCK('Paso 5', 'Que se enteren', ['Una publicación o historia avisando y el enlace en la bio de tus redes']),
   (cta('¿Cuántos <span class="g">tienes ya</span>?', 'Si te falta alguno, te ayudamos a tenerlo listo antes de que empiecen.', 'Escríbenos 👇'), {}),
 ]),
]
