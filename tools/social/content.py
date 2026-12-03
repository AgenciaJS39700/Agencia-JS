# Contenido de los carruseles 7 – 13 dic 2026 (Agencia JS)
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

POSTS = [
 ('2026-12-07-ausencia-whatsapp', [
   ('<div class="tag">Consejo rápido 💬</div><h1>¿Cierras por el puente? <span class="g">Que WhatsApp conteste por ti</span></h1><p style="margin-top:44px">3 mensajes de ausencia listos para copiar en WhatsApp Business. Desliza 👉</p>', {}),
   BLOCK('Cómo se activa', 'En un minuto', ['Abre WhatsApp Business › Herramientas para la empresa', 'Entra en «Mensaje de ausencia» y actívalo', 'Elige «Horario personalizado» con las fechas del puente']),
   (TPL('Plantilla 1 · Cerrado por festivo', '¡Hola! Estamos cerrados por el festivo y volvemos el [día] a las [hora]. Déjanos tu mensaje y te contestamos en cuanto abramos 😊'), {}),
   (TPL('Plantilla 2 · Para pedir cita', '¡Hola! Ahora no podemos contestar. Si quieres cita, dinos qué día y hora te vienen bien y te la confirmamos al volver 📅'), {}),
   (TPL('Plantilla 3 · Para tiendas', '¡Hola! Hoy estamos cerrados. Tienes horarios y productos en [tu web]. Si nos dices lo que buscas, te lo apartamos al abrir 🎁'), {}),
   (cta('¿Y si te escriben <span class="g">desde tu web</span>?', 'Ponemos el botón de WhatsApp en tu web para que las consultas te lleguen directas.', 'Escríbenos 👇'), {}),
 ]),
 ('2026-12-09-textos-web', [
   ('<div class="tag">Así no / Así sí ✍️</div><h1>4 frases de tu web <span class="g">que no te traen clientes</span></h1><p style="margin-top:44px">Y cómo cambiarlas para que te escriban. Desliza 👉</p>', {}),
   SINO(1, 'La presentación', '«Somos una empresa líder con años de experiencia»', '«Arreglamos tu móvil en el día, con presupuesto antes de empezar»'),
   SINO(2, 'El botón', '«Enviar»', '«Pedir cita por WhatsApp»'),
   SINO(3, 'Los precios', '«Consúltanos»', '«Desde [precio]. Te confirmamos el importe exacto antes»'),
   SINO(4, 'El cierre', '«Para más información, contacte con nosotros»', '«¿Te va bien mañana? Escríbenos y te decimos qué hueco hay»'),
   (cta('¿Te reescribimos <span class="g">la portada</span>?', 'Te decimos gratis qué frases cambiar en tu web para que se entienda a la primera.', 'Escríbenos 👇'), {}),
 ]),
 ('2026-12-11-velocidad-web', [
   ('<div class="tag">Prueba de 30 segundos ⚡</div><h1>¿Tu web carga rápido <span class="g">en el móvil</span>?</h1><p style="margin-top:44px">Compruébalo gratis con una herramienta de Google. Desliza 👉</p>', {}),
   BLOCK('Paso 1', 'Haz la prueba', ['Entra en PageSpeed Insights (gratis, de Google)', 'Pega la dirección de tu web y pulsa «Analizar»', 'Mira la pestaña «Móvil», no la de ordenador']),
   BLOCK('Paso 2', 'Qué mirar', ['La nota de «Rendimiento», de 0 a 100', 'Verde: vas bien. Naranja o rojo: hay margen de mejora', 'Las sugerencias de abajo dicen qué pesa más']),
   BLOCK('Paso 3', 'Los arreglos más típicos', ['Fotos demasiado pesadas: redúcelas antes de subirlas', 'Plugins o añadidos que ya no usas', 'Vídeos que se cargan solos nada más entrar']),
   (cta('¿Te sale en rojo? <span class="g">Lo miramos contigo</span>', 'Te explicamos gratis qué frena tu web y cómo arreglarlo.', 'Escríbenos 👇'), {}),
 ]),
 ('2026-12-12-clientes-diciembre', [
   ('<div class="tag">Diciembre en tu negocio 😅</div><h1>Los 4 clientes que <span class="g">seguro que te han escrito</span></h1><p style="margin-top:44px">¿Con cuál te identificas? Desliza 👉</p>', {}),
   TYPE('🌙', 'El de las 23:00', '«¿Tenéis hueco mañana a primera hora?»', 'Mensaje de ausencia y reserva desde tu web.'),
   TYPE('🏃', 'El de última hora', '«¿Abrís el 24 por la tarde?»', 'Horario de festivos en Google y en tu web.'),
   TYPE('📍', 'El del «abierto ahora»', 'Te busca en Google Maps con prisa… y elige al que sale con horario.', 'Ficha de Google con horario y fotos al día.'),
   TYPE('💸', 'El del «precio por privado»', '«Hola, ¿cuánto cuesta?» (por quinta vez esta semana)', 'Precios orientativos en tu web.'),
   (cta('¿Cuál te escribe <span class="g">más</span>?', 'Cuéntanoslo en comentarios. Te decimos cómo ahorrarte ese mensaje.', 'Comenta 👇'), {}),
 ]),
 ('2026-12-13-busca-como-cliente', [
   ('<div class="tag">Reto de domingo 🔍</div><h1>Busca «tu servicio cerca de mí» <span class="g">como si fueras cliente</span></h1><p style="margin-top:44px">Fíjate en estas 6 cosas. ¿Te elegirías a ti?</p>', {}),
   BLOCK('En 3 segundos', 'Lo primero que ve', ['¿Sales en el mapa o hay que bajar mucho?', '¿Tus fotos son recientes y reales?']),
   BLOCK('Antes de decidir', 'Lo que da confianza', ['¿El horario está actualizado?', '¿Respondes a las opiniones, buenas y malas?']),
   BLOCK('Para contactar', 'Lo que le hace escribirte', ['¿Hay web con servicios y precios claros?', '¿Puede escribirte por WhatsApp en un toque?']),
   (cta('¿Te elegirías <span class="g">a ti</span>?', 'Dinos qué has visto y te ayudamos a mejorarlo, gratis.', 'Comenta 👇'), {}),
 ]),
]
