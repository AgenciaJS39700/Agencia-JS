# Contenido de los carruseles 4 – 10 ene 2027 (Agencia JS)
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


def VF(n, claim, ok, why):
    col, lab = ('#86efac', 'Verdadero ✅') if ok else ('#fca5a5', 'Falso ❌')
    cls = 'real' if ok else 'flag'
    return (f'<div class="step">Afirmación {n}</div><h2 style="font-size:66px">«{claim}»</h2>'
            f'<div class="{cls}" style="margin-top:44px;display:block"><b style="color:{col};font-size:34px">{lab}</b><span style="font-size:36px;line-height:1.4;color:#fafafa">{why}</span></div>', {})

TIERC = {'S': ('#e8c766', 'rgba(232,199,102,.12)'), 'A': ('#86efac', 'rgba(34,197,94,.10)'), 'B': ('#7cc0ff', 'rgba(58,155,255,.10)'), 'C': ('#fca5a5', 'rgba(239,68,68,.10)')}
def TIER(t, title, items):
    c, bg = TIERC[t]
    rows = ''.join(f'<div class="check"><i style="border-color:{c};color:{c}">•</i><span>{x}</span></div>' for x in items)
    return (f'<div style="display:flex;align-items:center;gap:34px;margin-bottom:20px"><div style="width:170px;height:170px;border-radius:36px;background:{bg};border:4px solid {c};color:{c};font-family:Inter Display;font-size:120px;font-weight:800;display:flex;align-items:center;justify-content:center">{t}</div>'
            f'<h2 style="font-size:64px;margin:0">{title}</h2></div>{rows}', {})

def OPI(n, op, why):
    return (f'<div class="myth" style="color:#fdba74;background:rgba(251,146,60,.12);border-color:rgba(251,146,60,.5)">Opinión impopular #{n} 🌶️</div><h2 style="font-size:70px">{op}</h2>'
            f'<div class="fix"><b>Por qué</b><span>{why}</span></div>', {})

POSTS = [
 ('2027-01-04-cuesta-enero', [
   ('<div class="tag">Cuesta de enero 🧗</div><h1>5 mejoras para tu negocio que <span class="g">no cuestan dinero</span></h1><p style="margin-top:44px">Solo un rato y ganas de hacerlo. Desliza 👉</p>', {}),
   V('1', 'Quita el horario de Navidad', 'En tu ficha de Google, en la web y en la bio de tus redes.', 'Revisa también los festivos de enero marcados como horario especial.'),
   V('2', 'Responde las opiniones pendientes', 'Las buenas y las no tan buenas. Desde tu perfil de Google, gratis.', 'Una respuesta corta y amable vale más que ninguna.'),
   V('3', 'Sube 3 fotos de esta semana', 'El local, tu equipo o un trabajo recién terminado.', 'Con luz natural y el móvil en horizontal quedan mejor en la ficha.'),
   V('4', 'Prepara un mensaje de bienvenida', 'En WhatsApp Business puedes dejar una respuesta automática gratis.', 'Pon tu horario y un enlace a tu web para resolver dudas rápido.'),
   V('5', 'Revisa el enlace de tu bio', '¿Lleva a tu web, a tu WhatsApp o a una página que ya no existe?', 'Pruébalo tú desde el móvil, como lo haría un cliente.'),
   (cta('¿Cuántas <span class="g">haces esta semana</span>?', 'Y si quieres ir un paso más allá, te revisamos gratis tu web y tu ficha.', 'Escríbenos 👇'), {}),
 ]),
 ('2027-01-06-verdadero-falso', [
   ('<div class="tag">Quiz de Reyes 👑</div><h1>¿Verdadero o falso? <span class="g">Edición Google</span></h1><p style="margin-top:44px">Apunta tus respuestas antes de mirar la solución. Desliza 👉</p>', {}),
   VF(1, 'El horario de mi ficha de Google lo puedo cambiar yo, gratis', True, 'Desde tu Perfil de Empresa en Google, en pocos minutos. También los horarios especiales de festivos.'),
   VF(2, 'Responder una opinión negativa solo empeora las cosas', False, 'Una respuesta educada demuestra a los demás clientes que te importa su experiencia.'),
   VF(3, 'Si pongo “el mejor de la zona” en el nombre, saldré primero', False, 'Google pide usar el nombre real del negocio. Añadir palabras extra va contra sus normas.'),
   VF(4, 'Las fotos de la ficha ayudan a decidir', True, 'Enseñan qué se va a encontrar el cliente antes de ir. Mejor si son reales y recientes.'),
   VF(5, 'Si mi web va lenta en el móvil, alguien se irá antes de verla', True, 'Mucha gente busca desde el móvil y con prisa. Que cargue rápido es parte de causar buena impresión.'),
   (cta('¿Cuántas <span class="g">has acertado</span>?', 'Dinos tu resultado en comentarios. Si quieres, revisamos tu ficha gratis.', 'Comenta 👇'), {}),
 ]),
 ('2027-01-08-tier-list-web', [
   ('<div class="tag">Tier list 📊</div><h1>Lo que hace que <span class="g">te escriban</span> desde tu web</h1><p style="margin-top:44px">De imprescindible a lo que sobra. Desliza 👉</p>', {}),
   TIER('S', 'Imprescindible', ['Botón de WhatsApp o llamada a un toque', 'Se entiende qué haces en 3 segundos']),
   TIER('A', 'Muy recomendable', ['Horario y mapa para llegar', 'Fotos reales de tu trabajo y del local']),
   TIER('B', 'Suma puntos', ['Opiniones de tus clientes a la vista', 'Precios orientativos o «desde»']),
   TIER('C', 'Lo que sobra', ['«Bienvenidos a nuestra web» como titular', 'Música o vídeos que se ponen solos', 'Formularios de diez campos']),
   (cta('¿Tu web tiene <span class="g">todo lo S</span>?', 'Te la revisamos gratis y te decimos en qué tier está cada cosa.', 'Escríbenos 👇'), {}),
 ]),
 ('2027-01-09-opiniones-impopulares', [
   ('<div class="tag">Sin filtro 🌶️</div><h1>Opiniones impopulares <span class="g">sobre las webs</span> de negocio</h1><p style="margin-top:44px">¿Estás de acuerdo? Desliza y dinos cuál te escuece 👉</p>', {}),
   OPI(1, 'Tu web no necesita diez páginas', 'Para muchos negocios locales, una sola página clara convierte mejor que un laberinto de menús.'),
   OPI(2, 'Un vídeo con el móvil puede funcionar mejor que uno perfecto', 'En Reels y TikTok lo natural conecta. Lo importante es que se entienda y enganche al principio.'),
   OPI(3, 'No tienes que estar en todas las redes', 'Mejor dos redes bien llevadas que cinco abandonadas desde hace meses.'),
   OPI(4, 'El formulario de contacto largo espanta clientes', 'Si escribirte cuesta, muchos lo dejan para luego. Un WhatsApp a un toque es más fácil.'),
   (cta('¿Con cuál <span class="g">no estás de acuerdo</span>?', 'Abrimos debate en comentarios. Y si quieres una web sencilla y clara, hablamos.', 'Comenta 👇'), {}),
 ]),
 ('2027-01-10-responder-opinion-negativa', [
   ('<div class="tag">Guía rápida 🛟</div><h1>Te han dejado una <span class="g">opinión negativa</span>. ¿Y ahora qué?</h1><p style="margin-top:44px">4 pasos y una plantilla para responder bien. Guárdalo 🔖</p>', {}),
   V('1', 'No respondas en caliente', 'Léela, respira y vuelve a ella con calma.', 'Responde en pocos días: que se vea que estás pendiente.', 'Consejo'),
   V('2', 'Agradece y escucha', 'Da las gracias por contarlo y nombra el problema concreto.', 'Así demuestras que la has leído de verdad, no que copias y pegas.', 'Consejo'),
   V('3', 'Discúlpate sin excusas', 'Si algo salió mal, reconócelo. Si no, explícalo con educación y en dos líneas.', 'Recuerda que la respuesta la leen también tus futuros clientes.', 'Consejo'),
   V('4', 'Lleva la conversación fuera', 'Ofrece un teléfono o WhatsApp para arreglarlo en privado.', 'Nunca publiques datos personales del cliente en la respuesta.', 'Consejo'),
   (TPL('Plantilla para copiar', 'Hola, [nombre]. Gracias por contarnos tu experiencia y sentimos que [lo que pasó]. No es lo que queremos para nadie. Escríbenos al [teléfono] y lo vemos juntos. Un saludo, [tu nombre].', 'Respuesta del propietario · Google'), {}),
   (cta('¿Tienes alguna <span class="g">sin responder</span>?', 'Te ayudamos a poner al día tu ficha de Google y tus opiniones.', 'Escríbenos 👇'), {}),
 ]),
]
