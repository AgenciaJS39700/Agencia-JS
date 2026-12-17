# Contenido de los carruseles 21 – 27 dic 2026 (Agencia JS)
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
 ('2026-12-21-esto-o-esto-web', [
   ('<div class="tag">¿Esto o esto? 🤔</div><h1>5 decisiones de tu web: <span class="g">¿cuál eliges?</span></h1><p style="margin-top:44px">Elige A o B en cada una y compara con lo que haríamos nosotros. Desliza 👉</p>', {}),
   ('<div class="step">Decisión 1</div><h2>¿Cómo te contactan?</h2>' + VS('Formulario de contacto', 'Botón de WhatsApp y llamar') + '<div class="fix"><b>Nosotros</b><span>B, y el formulario como extra. En el móvil, un toque gana.</span></div>', {}),
   ('<div class="step">Decisión 2</div><h2>¿Qué fotos pones?</h2>' + VS('Fotos de banco de imágenes', 'Fotos reales de tu local y tu equipo') + '<div class="fix"><b>Nosotros</b><span>B. Aunque sean sencillas, generan más confianza que una foto que sale en mil webs.</span></div>', {}),
   ('<div class="step">Decisión 3</div><h2>¿Tu carta o catálogo?</h2>' + VS('Un PDF para descargar', 'Una página que se lee en el móvil') + '<div class="fix"><b>Nosotros</b><span>B. El PDF obliga a hacer zoom y Google lo entiende peor.</span></div>', {}),
   ('<div class="step">Decisión 4</div><h2>¿Y los precios?</h2>' + VS('«Consultar precio»', 'Precios o «desde…» a la vista') + '<div class="fix"><b>Nosotros</b><span>B siempre que puedas. Quien ve un precio orientativo pregunta con más ganas.</span></div>', {}),
   ('<div class="step">Decisión 5</div><h2>¿Qué va arriba del todo?</h2>' + VS('«Bienvenidos a nuestra web»', 'Qué haces, dónde y un botón') + '<div class="fix"><b>Nosotros</b><span>B. En 3 segundos el cliente debe saber si estás en el sitio correcto.</span></div>', {}),
   (cta('¿Cuántas <span class="g">B</span> has elegido?', 'Cuéntanoslo en comentarios. Si dudas con alguna, te ayudamos.', 'Comenta 👇'), {}),
 ]),
 ('2026-12-23-felicitar-clientes', [
   ('<div class="tag">Plantillas listas para copiar ✍️</div><h1>Cómo felicitar las fiestas <span class="g">a tus clientes</span></h1><p style="margin-top:44px">3 mensajes cortos, cercanos y sin parecer publicidad. Guárdalo 🔖</p>', {}),
   (TPL('Para WhatsApp', '¡Hola! 🎄 Solo queríamos daros las gracias por confiar en nosotros este año. Os deseamos unas felices fiestas. El 24 y el 31 abrimos hasta las 14:00. ¡Nos vemos en 2027!', 'Mensaje a tus clientes · WhatsApp') + '<div class="fix"><b>Truco</b><span>Mándalo a tus clientes, nunca a una lista comprada. Cambia el horario por el tuyo.</span></div>', {}),
   (TPL('Para tus redes', 'Este año habéis sido lo mejor del negocio 🙌 Gracias por cada visita, cada mensaje y cada recomendación. ¡Felices fiestas de parte de todo el equipo!', 'Publicación · Instagram y Facebook') + '<div class="fix"><b>Truco</b><span>Acompáñalo con una foto real del equipo. Funciona mejor que una postal genérica.</span></div>', {}),
   (TPL('Para tu ficha de Google', '🎄 Horario de fiestas: 24 y 31 de 9:00 a 14:00. 25 de diciembre y 1 de enero, cerrado. ¡Gracias por este año y felices fiestas!', 'Novedad · Perfil de Empresa de Google') + '<div class="fix"><b>Truco</b><span>Publícalo como novedad y marca también el horario especial en la ficha.</span></div>', {}),
   (cta('¿Ya has <span class="g">felicitado</span> a tus clientes?', 'Si quieres, te ayudamos a dejar tu web y tu ficha listas para 2027.', 'Escríbenos 👇'), {}),
 ]),
 ('2026-12-24-tres-fantasmas', [
   ('<div class="tag">Cuento de Navidad 🕯️</div><h1>Los 3 fantasmas <span class="g">de tu negocio</span></h1><p style="margin-top:44px">Esta noche vienen a visitarte. Desliza 👉</p>', {}),
   ('<div class="emoji">👻</div><div class="step">Fantasma de las webs pasadas</div><h2>«¿Te acuerdas de cuándo hiciste tu web?»</h2><p>Fotos de hace años, un horario que ya no es y un «© 2017» abajo del todo.</p><div class="fix"><b>Consejo</b><span>Si no recuerdas la última vez que la tocaste, toca revisarla.</span></div>', {}),
   ('<div class="emoji">🕯️</div><div class="step">Fantasma de la web presente</div><h2>«Mira lo que ve hoy un cliente en su móvil»</h2><p>Busca tu negocio en Google desde el móvil, como lo haría alguien que no te conoce.</p><div class="fix"><b>Consejo</b><span>¿Se entiende qué haces? ¿Puedes escribirte en un toque?</span></div>', {}),
   ('<div class="emoji">🔮</div><div class="step">Fantasma de la web futura</div><h2>«Así podría ser tu enero»</h2><p>Una web clara, la ficha de Google al día y clientes que te encuentran y te escriben.</p><div class="fix"><b>Consejo</b><span>A diferencia del cuento, este futuro sí lo eliges tú.</span></div>', {}),
   (cta('¡Feliz <span class="g">Nochebuena</span>! 🎄', 'Gracias por estar aquí este año. Cuando quieras, revisamos tu web gratis.', 'Escríbenos 👇'), {}),
 ]),
 ('2026-12-26-propositos-2027', [
   ('<div class="tag">Propósitos de Año Nuevo 🥂</div><h1>5 propósitos <span class="g">que sí vas a cumplir</span> con tu negocio</h1><p style="margin-top:44px">Nada de apuntarse al gimnasio. Estos son cortos y realistas. Guárdalo 🔖</p>', {}),
   BLOCK('Propósito 1 y 2', 'Que te encuentren', ['Revisar la ficha de Google una vez al mes: horario, fotos y novedades', 'Responder todas las opiniones, también las malas, con educación']),
   BLOCK('Propósito 3', 'Que te escriban', ['Un botón de WhatsApp visible en la web y en la bio de tus redes']),
   BLOCK('Propósito 4', 'Que te vean', ['Grabar un vídeo vertical corto a la semana: el día a día del negocio vale']),
   BLOCK('Propósito 5', 'Que te recomienden', ['Pedir opinión a los clientes contentos, con naturalidad y sin presión']),
   (cta('¿Cuál vas a <span class="g">cumplir primero</span>?', 'Dinos el número en comentarios. Te echamos una mano con cualquiera de ellos.', 'Comenta 👇'), {}),
 ]),
 ('2026-12-27-red-green-flags', [
   ('<div class="tag">Red flags vs green flags 🚩</div><h1>Antes de contratar tu web, <span class="g">fíjate en esto</span></h1><p style="margin-top:44px">Si en enero vas a renovar o estrenar web, guárdalo 🔖</p>', {}),
   ('<div class="step">El dominio</div><h2>¿A nombre de quién está?</h2><div class="flag"><i>🚩</i><span><b>Red flag</b>Está a nombre de quien te hace la web y no sabes cómo recuperarlo.</span></div><div class="flag ok"><i>✅</i><span><b>Green flag</b>Está a tu nombre y tienes acceso.</span></div>', {}),
   ('<div class="step">Las promesas</div><h2>¿Qué te aseguran?</h2><div class="flag"><i>🚩</i><span><b>Red flag</b>«Serás el primero en Google en una semana».</span></div><div class="flag ok"><i>✅</i><span><b>Green flag</b>Te explican qué se hace y qué depende de cada caso.</span></div>', {}),
   ('<div class="step">El móvil</div><h2>¿Cómo se ve en el teléfono?</h2><div class="flag"><i>🚩</i><span><b>Red flag</b>Te enseñan la web solo en un ordenador grande.</span></div><div class="flag ok"><i>✅</i><span><b>Green flag</b>Te la enseñan primero en el móvil, que es donde te miran.</span></div>', {}),
   ('<div class="step">Después de entregar</div><h2>¿Y si algo falla?</h2><div class="flag"><i>🚩</i><span><b>Red flag</b>Nadie sabe decirte quién la arregla ni cómo.</span></div><div class="flag ok"><i>✅</i><span><b>Green flag</b>Sabes a quién escribir y qué incluye el mantenimiento.</span></div>', {}),
   (cta('¿Has visto alguna <span class="g">red flag</span>?', 'Cuéntanosla en comentarios. Si tienes dudas con tu web, te la revisamos gratis.', 'Escríbenos 👇'), {}),
 ]),
]
