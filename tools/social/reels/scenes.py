import asyncio, os
D = os.path.dirname(os.path.abspath(__file__))
from playwright.async_api import async_playwright
BASE = """<!doctype html><html lang="es"><head><meta charset="utf-8"><style>
*{box-sizing:border-box;margin:0;padding:0}body{background:#000;font-family:Inter,sans-serif}
.s{width:1080px;height:1920px;position:relative;overflow:hidden;background:#0a0a0a;color:#d4d4d8;display:flex;flex-direction:column;justify-content:center;padding:0 96px}
.grid{position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,.035) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.035) 1px,transparent 1px);background-size:60px 60px}
.glow{position:absolute;width:1200px;height:1200px;border-radius:50%;background:radial-gradient(circle,rgba(58,155,255,.32),rgba(2,98,216,0) 65%);right:-500px;top:-400px}
.glow.g2{background:radial-gradient(circle,rgba(212,175,55,.22),rgba(212,175,55,0) 65%);left:-560px;bottom:-500px;top:auto;right:auto}
.glow.or{background:radial-gradient(circle,rgba(251,146,60,.30),rgba(251,146,60,0) 65%)}
.in{position:relative;z-index:2}
.brand{position:absolute;top:120px;left:96px;z-index:3;display:flex;align-items:center;gap:22px;color:#fafafa;font-weight:700;font-size:40px;letter-spacing:.04em}
.brand img{width:90px;height:90px}
h1{font-family:"Inter Display","Inter";color:#fafafa;font-size:118px;line-height:1.03;font-weight:800;letter-spacing:-.02em}
h1 .g{color:#e8c766}
p{font-size:50px;line-height:1.4;color:#c4c4cc;margin-top:56px}
.tag{display:inline-block;border:3px solid rgba(232,199,102,.5);color:#e8c766;border-radius:80px;padding:16px 38px;font-size:36px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;margin-bottom:60px}
.cta{background:linear-gradient(135deg,#3a9bff,#0262d8);color:#fff;border-radius:100px;padding:38px 64px;font-size:54px;font-weight:700;display:inline-block;margin-top:70px}
.contact{margin-top:64px;font-size:50px;line-height:1.75;color:#fafafa}.contact i{font-style:normal;color:#e8c766}
.note{background:#1c1c1f;border:2px solid rgba(255,255,255,.12);border-radius:44px;padding:64px 60px;box-shadow:0 30px 80px rgba(0,0,0,.6)}
.note .h{display:flex;align-items:center;gap:20px;color:#8a8a93;font-size:34px;margin-bottom:34px}
.note .h b{width:70px;height:70px;border-radius:50%;background:#2a2a2e;display:flex;align-items:center;justify-content:center;color:#fafafa;font-size:34px}
.note .t{font-size:70px;line-height:1.25;color:#fafafa;font-weight:600}
.note .sig{margin-top:40px;font-size:64px;color:#e8c766;font-weight:800;text-align:right}
.counter{font-family:"Inter Display";font-size:330px;font-weight:800;color:#fafafa;line-height:1}
.react{font-size:260px;line-height:1;margin-top:40px}
.lab{font-size:54px;color:#c4c4cc;margin-bottom:30px}
.stars{color:#fbbc04;font-size:90px;letter-spacing:8px}
.small{font-size:32px;color:#8a8a93;margin-top:60px}
.fact{font-size:84px;line-height:1.2;color:#fafafa;font-weight:700}
.fact .g{color:#fb923c}
.pill{display:inline-block;background:rgba(251,146,60,.12);border:3px solid rgba(251,146,60,.5);color:#fdba74;border-radius:80px;padding:16px 38px;font-size:36px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;margin-bottom:60px}
.old{background:#c0c0c0;border:6px outset #e0e0e0;font-family:'Comic Sans MS','Times New Roman',serif;color:#000;padding:30px}
.old .mar{background:#000080;color:#ff0;font-size:44px;padding:10px;font-weight:bold}
.old h2{font-size:72px;color:#f0f;text-align:center;margin:26px 0;text-shadow:3px 3px #0ff}
.old .uc{background:#ff0;color:#000;font-size:44px;text-align:center;padding:16px;border:4px dashed #000}
.old .cnt{font-family:monospace;font-size:40px;background:#000;color:#0f0;display:inline-block;padding:8px 16px;margin-top:20px}
.old p{color:#000;font-size:40px;margin-top:20px}
.new{background:#0f0f12;border:2px solid rgba(255,255,255,.12);border-radius:48px;overflow:hidden;box-shadow:0 40px 90px rgba(0,0,0,.6)}
.new .hero{height:560px;background:linear-gradient(135deg,#3a9bff,#0262d8);display:flex;flex-direction:column;justify-content:flex-end;padding:50px;color:#fff}
.new .hero b{font-size:84px;line-height:1.05}.new .hero span{font-size:40px;opacity:.9;margin-top:14px}
.new .row{display:flex;gap:24px;padding:40px 50px}
.new .btn{flex:1;text-align:center;border-radius:30px;padding:30px;font-size:40px;font-weight:700}
.new .b1{background:#25d366;color:#05230f}.new .b2{background:#fafafa;color:#0a0a0a}
.new .info{padding:0 50px 50px;font-size:38px;color:#c4c4cc;line-height:1.6}
</style></head><body>"""
BR = '<div class="brand"><img src="../logo.svg">AGENCIA JS</div>'
END = lambda title, sub, btn='agencia-js.com': (f'<section class="s"><div class="grid"></div><div class="glow"></div><div class="glow g2"></div>{BR}<div class="in">'
       f'<div class="tag">Auditoría gratis</div><h1>{title}</h1><p>{sub}</p><div class="cta">{btn}</div>'
       '<div class="contact">WhatsApp <i>628 22 47 19</i><br>WhatsApp <i>688 93 33 08</i><br>info@agencia-js.com</div></div></section>')
def S(inner, extra=''):
    return f'<section class="s"><div class="grid"></div><div class="glow {extra}"></div>{BR}<div class="in">{inner}</div></section>'
def NOTE(t):
    return S(f'<div class="note"><div class="h"><b>?</b>Mensaje anónimo · ahora</div><div class="t">{t}</div><div class="sig">—A</div></div>')

SEARCH = ('<div style="background:#fff;border-radius:60px;padding:34px 46px;font-size:46px;color:#202124;display:flex;gap:24px;align-items:center;box-shadow:0 30px 70px rgba(0,0,0,.6)">🔍 <span>[tu servicio] cerca de mí</span></div>'
  '<div style="background:#fff;border-radius:40px;padding:50px;margin-top:40px;color:#202124;box-shadow:0 30px 70px rgba(0,0,0,.6)">'
  '<div style="font-size:62px;font-weight:800">Tu Negocio</div><div style="color:#fbbc04;font-size:50px;margin:12px 0">★★★★★ <span style="color:#5f6368;font-size:36px">Reseñas</span></div>'
  '<div style="font-size:40px;color:#5f6368"><b style="color:#188038">Abre mañana</b> · 9:00</div>'
  '<div style="display:flex;gap:20px;margin-top:36px"><div style="flex:1;text-align:center;background:#1a73e8;color:#fff;border-radius:40px;padding:24px;font-size:38px;font-weight:700">Sitio web</div><div style="flex:1;text-align:center;border:3px solid #1a73e8;color:#1a73e8;border-radius:40px;padding:24px;font-size:38px;font-weight:700">Cómo llegar</div></div></div>')
CHAT = ('<div style="background:#0b141a;border-radius:44px;padding:50px;box-shadow:0 30px 80px rgba(0,0,0,.6);border:2px solid rgba(255,255,255,.1)">'
  '<div style="color:#8a8a93;font-size:34px;margin-bottom:30px">WhatsApp · Tu Negocio</div>'
  '<div style="background:#005c4b;color:#fff;border-radius:34px 34px 8px 34px;padding:34px 40px;font-size:52px;line-height:1.3;margin-left:80px">¡Hola! ¿Tenéis hueco mañana por la mañana? 🙏<div style="text-align:right;font-size:30px;color:#a7d7c5;margin-top:10px">23:04 ✓✓</div></div></div>'
  '<p>Mensaje recibido mientras tú descansas.</p>')
CHECKS = lambda items: ''.join(f'<div style="display:flex;gap:30px;align-items:flex-start;font-size:54px;line-height:1.3;color:#fafafa;margin-top:44px"><span style="flex:none;width:84px;height:84px;border-radius:22px;border:4px solid #e8c766;color:#e8c766;display:flex;align-items:center;justify-content:center;font-weight:800">{i}</span><span>{t}</span></div>' for i,t in enumerate(items,1))

PILL = lambda t, c='#fdba74', bg='rgba(251,146,60,.12)', bd='rgba(251,146,60,.5)': f'<div class="pill" style="color:{c};background:{bg};border-color:{bd}">{t}</div>'
EXP = lambda t: S(PILL('Expectativa ✨','#86efac','rgba(34,197,94,.12)','rgba(34,197,94,.5)') + f'<div class="fact">{t}</div>')
REA = lambda t: S(PILL('Realidad 😬') + f'<div class="fact">{t}</div>', 'or')
TELL = lambda lab, inner: S('<div class="pill">Dime que tu web es antigua…</div>' + f'<div class="lab">{lab}</div>' + inner, 'or')

RATE = lambda item, score, why, bad=False: S(f'<div class="pill"{"" if bad else " style=\'color:#86efac;background:rgba(34,197,94,.12);border-color:rgba(34,197,94,.5)\'"}>Puntuamos 📝</div>'
       f'<div class="lab">{item}</div><div class="counter" style="color:{"#fb923c" if bad else "#86efac"}">{score}<span style="font-size:140px;color:#8a8a93">/10</span></div><p>{why}</p>', 'or' if bad else '')
GOT = lambda pedi, llego: S('<div class="pill" style="color:#86efac;background:rgba(34,197,94,.12);border-color:rgba(34,197,94,.5)">Lo que pedí 🛒</div>'
       f'<div class="fact" style="font-size:72px">{pedi}</div>'
       '<div class="pill" style="margin-top:90px">Lo que me llegó 📦</div>'
       f'<div class="fact" style="font-size:72px">{llego}</div>', 'or')

WRAP = lambda lab, big, sub, extra='': S(PILL('Tu año 2026 · versión negocio 🎧','#c4b5fd','rgba(167,139,250,.12)','rgba(167,139,250,.5)')
       + f'<div class="lab">{lab}</div><div class="fact" style="font-size:92px">{big}</div><p>{sub}</p>', extra)
DOOR = lambda n, tip, sub: S(f'<div class="pill" style="color:#fca5a5;background:rgba(239,68,68,.12);border-color:rgba(239,68,68,.5)">Casilla {n} 🎁</div>'
       f'<div class="counter" style="color:#e8c766;font-size:260px">{n}</div><div class="fact" style="font-size:80px;margin-top:30px">{tip}</div><p>{sub}</p>')

RED = lambda t: PILL(t,'#fca5a5','rgba(239,68,68,.12)','rgba(239,68,68,.5)')
BASKET = lambda n, emo, item, why, got: S(RED(f'Brr basket · versión negocio 🧺') +
       f'<div style="display:flex;align-items:center;gap:40px"><div class="react" style="margin-top:0">{emo}</div><div class="counter" style="font-size:160px;color:#e8c766">+{n}</div></div>'
       f'<div class="fact" style="font-size:86px;margin-top:40px">{item}</div><p>{why}</p>'
       '<div style="margin-top:70px;display:flex;gap:22px;font-size:90px">' + ''.join(f'<span style="opacity:{1 if i < n else .18}">{e}</span>' for i, e in enumerate(got)) + '</div>')
BK = ['🌐','📍','💬','📲','🎬']
DECIMO = lambda n, numero, q, sub: S('<div style="background:linear-gradient(135deg,#f6ecd0,#e9d8a6);border-radius:36px;padding:56px 54px;color:#3b2f12;box-shadow:0 30px 80px rgba(0,0,0,.6);border:4px dashed #b8963e">'
       f'<div style="display:flex;justify-content:space-between;font-size:34px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:#8a6d1f"><span>Número {n}</span><span>Sorteo: tu negocio</span></div>'
       f'<div style="font-family:Georgia,serif;font-size:124px;font-weight:800;margin:30px 0 10px;letter-spacing:.04em">{numero}</div>'
       f'<div style="font-size:52px;line-height:1.25;font-weight:700">{q}</div></div><p>{sub}</p>')


GREEN = lambda t: PILL(t,'#86efac','rgba(34,197,94,.12)','rgba(34,197,94,.5)')
LETTER = lambda n, wish, sub: S(RED(f'Deseo {n} 🎅') +
       '<div style="background:linear-gradient(180deg,#fbf6ea,#efe4c8);border-radius:36px;padding:60px 56px;color:#3b2f12;box-shadow:0 30px 80px rgba(0,0,0,.6);transform:rotate(-1.5deg)">'
       '<div style="font-family:Georgia,serif;font-size:44px;font-style:italic;color:#8a6d1f">Querido Papá Noel, mi negocio es una talla…</div>'
       f'<div style="font-size:78px;line-height:1.15;font-weight:800;margin-top:34px">{wish}</div></div><p>{sub}</p>')
BTW = lambda emo, t, sub: S(GREEN('Mientras tanto, tu web btw 💻') +
       f'<div class="react" style="margin-top:0">{emo}</div><div class="fact" style="font-size:88px;margin-top:40px">{t}</div><p>{sub}</p>')
GOLD = lambda t: PILL(t,'#e8c766','rgba(232,199,102,.12)','rgba(232,199,102,.5)')
INOC = lambda frase, verdad: S(PILL('Frases que no cuelan 🙃') + f'<div class="fact" style="font-size:80px">{frase}</div>'
       '<div style="display:inline-block;margin-top:70px;background:#fafafa;color:#0a0a0a;border-radius:24px;padding:26px 44px;font-size:76px;font-weight:800;transform:rotate(-4deg);box-shadow:0 20px 50px rgba(0,0,0,.6)">¡Inocente! 🐟</div>'
       f'<p>{verdad}</p>', 'or')
UVA = lambda start, items: S(GOLD(f'Campanadas {start} a {start+len(items)-1} 🔔') + '<div class="react" style="margin-top:0;font-size:180px">🍇</div>'
       + ''.join(f'<div style="display:flex;gap:30px;align-items:flex-start;font-size:56px;line-height:1.3;color:#fafafa;margin-top:48px"><span style="flex:none;width:96px;height:96px;border-radius:50%;background:linear-gradient(135deg,#a78bfa,#6d28d9);color:#fff;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:48px">{start+k}</span><span>{t}</span></div>' for k, t in enumerate(items)))

SLICE = lambda n, item, win, sub: S(GOLD(f'Porción {n} 👑') +
       '<div style="background:linear-gradient(135deg,#f3d9a4,#d9a35b);border-radius:200px 200px 40px 40px;padding:70px 60px 60px;color:#3b2410;box-shadow:0 30px 80px rgba(0,0,0,.6);border:6px solid #f7e7c4">'
       '<div style="display:flex;gap:18px;font-size:60px;margin-bottom:24px">🍒🍊🍈</div>'
       f'<div style="font-size:76px;line-height:1.15;font-weight:800">{item}</div></div>'
       + (f'<div style="display:inline-block;margin-top:70px;background:#16a34a;color:#fff;border-radius:28px;padding:28px 50px;font-size:84px;font-weight:800;transform:rotate(-3deg);box-shadow:0 20px 50px rgba(0,0,0,.6)">🎁 ¡Sorpresa!</div>' if win else
          f'<div style="display:inline-block;margin-top:70px;background:#7c4a1e;color:#fff;border-radius:28px;padding:28px 50px;font-size:84px;font-weight:800;transform:rotate(3deg);box-shadow:0 20px 50px rgba(0,0,0,.6)">🫘 Haba…</div>')
       + f'<p>{sub}</p>', '' if win else 'or')
BUB = lambda msgs: ('<div style="background:#0b141a;border-radius:44px;padding:44px;box-shadow:0 30px 80px rgba(0,0,0,.6);border:2px solid rgba(255,255,255,.1)">'
       '<div style="color:#8a8a93;font-size:34px;margin-bottom:26px">WhatsApp · Tu Negocio</div>'
       + ''.join(f'<div style="background:#202c33;color:#fff;border-radius:34px 34px 34px 8px;padding:28px 36px;font-size:50px;line-height:1.3;margin:0 90px 24px 0">{m}<div style="text-align:right;font-size:28px;color:#8a8a93;margin-top:8px">{h}</div></div>' for m, h in msgs)
       + '</div>')
REELS = {
 'reel-2027-01-05-roscon': [
   S(GOLD('Roscón de Reyes 👑') + '<div class="react" style="margin-top:0">👑</div><h1 style="margin-top:50px">El roscón de tu web: <span class="g">¿sorpresa o haba?</span></h1><p>Vamos porción a porción 👇</p>'),
   SLICE(1, 'Pedir cita por WhatsApp en un solo toque', True, 'Cuanto más fácil escribirte, más gente lo hace.'),
   SLICE(2, 'La web tarda una eternidad en abrir en el móvil', False, 'Y quien tiene prisa se va a la siguiente.'),
   SLICE(3, 'Horario al día en Google y en la web', True, 'Nadie llega a la puerta cerrada.'),
   SLICE(4, '«Contacto: rellene este formulario de doce campos»', False, 'Muchos lo dejan para luego… y luego no vuelven.'),
   S('<div class="react" style="margin-top:0">😉</div><h1 style="margin-top:50px">Ya sabes la tradición: <span class="g">al que le toca el haba, paga el roscón</span></h1><p>Mejor que a tu web le toquen sorpresas.</p>'),
   END('¿Cuántas sorpresas <span class="g">tiene tu web</span>?', 'Web, SEO local, tarjetas NFC de reseñas y vídeos para tu negocio.'),
 ],
 'reel-2027-01-07-vuelta-rutina': [
   S(PILL('POV 📱') + '<div class="react" style="margin-top:0">☕</div><h1 style="margin-top:50px">Primer día después de Reyes y <span class="g">abres el WhatsApp</span> del negocio</h1>', 'or'),
   S(BUB([('¿Abrís hoy?', '08:02'), ('¿Qué horario tenéis ahora?', '08:15'), ('¿Cuánto cuesta…?', '08:31')]) + '<p>Las mismas preguntas de siempre. Otra vez.</p>', 'or'),
   S(PILL('Spoiler 💡','#86efac','rgba(34,197,94,.12)','rgba(34,197,94,.5)') + '<div class="fact" style="font-size:96px">Muchas de esas preguntas <span class="g">se pueden responder solas</span></div>'),
   S('<div class="lab">Para que te pregunten menos:</div>' + CHECKS(['Horario al día en tu web y en Google', 'Precios orientativos o «desde» a la vista', 'Botón para pedir cita o escribirte en un toque', 'Mensaje automático en WhatsApp Business'])),
   S('<div class="react" style="margin-top:0">😌</div><h1 style="margin-top:50px">Y tú, a lo tuyo: <span class="g">atender a quien ya viene</span></h1><p>Menos mensajes repetidos, más tiempo para tu trabajo.</p>'),
   END('¿Cuál es la pregunta que <span class="g">más te repiten</span>?', 'Web, SEO local, tarjetas NFC de reseñas y vídeos para tu negocio.'),
 ],
}

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={"width":1080,"height":1920})
        for name, scenes in REELS.items():
            html = BASE + ''.join(scenes) + '</body></html>'
            open(f'{D}/{name}.html','w',encoding='utf-8').write(html)
            await pg.goto(f'file://{D}/{name}.html'); await pg.wait_for_timeout(500)
            for i,e in enumerate(await pg.query_selector_all('section.s'),1):
                await e.screenshot(path=f'{D}/{name}_{i:02d}.png')
        await b.close()
asyncio.run(main()); print('ok')
