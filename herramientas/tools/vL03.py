"""L03 · Pide que eliminen a un referido — grabación (h | v). Zona de líderes, datos de ejemplo (mock_lz)."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import lz
from rec import Grab
import mock_lz as M
FMT = sys.argv[1]
g = Grab(FMT, f'/home/claude/tut/rec/L03_{FMT}')
R = M.REFS
A, B, C = R[0], R[1], R[2]
# dos solicitudes que ya estaban en revisión (para mostrar qué pasa después)
M.SE[B['documento']] = {'e': 'P', 'c': 'Está repetido: lo registré dos veces con otra cédula.', 'f': M._f(M.HOY)}
M.SE[C['documento']] = {'e': 'P', 'c': 'Ya no apoya la campaña; me lo dijo en la última visita.', 'f': M._f(M.HOY)}
card = lambda r: f'.rcard[data-doc="{r["documento"]}"]'

lz.entrar(g)
g.js("() => window.scrollTo(0, 0)"); g.espera(800)
g.grabar()

# s1 · gancho
g.marca('s1')
g.espera(700); g.mover(card(A), 1000); g.espera(1600); g.mover(card(B) + ' .se-rc', 900); g.espera(1800); g.mover(card(A), 900); g.espera(900)

# s2 · botón rojo Eliminar
g.marca('s2')
g.mover(card(A) + ' [data-act="ceder"]', 800); g.espera(900)
g.tap(card(A) + ' .rc-btn.solelim', despues=1500)

# s3 · hoja con la causa obligatoria
g.marca('s3')
g.mover('.se-sheet .small.muted', 700); g.espera(1600)
g.tap('#se-enviar', despues=1800)
g.escribir('#se-causa', 'Se trasladó a Ibagué hace un año.', 75); g.espera(900)

# s4 · enviar
g.marca('s4')
g.tap('#se-enviar', despues=1800)
g.mover(card(A) + ' .se-rc', 800); g.espera(1800)
g.mover(card(A) + ' .rc-btn.solelim', 700); g.espera(1500)

# s5 · cambiar la causa o retractarse
g.marca('s5')
g.tap(card(A) + ' .se-rc', despues=1300)
g.mover('#se-causa', 500); g.page.locator('#se-causa').click(); g.page.keyboard.press('End')
g.page.keyboard.type(' Ya no vota en Villa Ejemplo.', delay=60); g.espera(700)
g.tap('#se-enviar', despues=1700)
g.tap(card(A) + ' .se-rc', despues=1300)
g.mover('#se-retirar', 700); g.espera(900)
g.tap('#se-retirar', despues=1900)

# s6 · lo que pasa después: una aprobada (sale sola) y una no aprobada
g.marca('s6')
g.mover(card(B) + ' .se-rc', 800); g.espera(4200)
R.remove(B); M.SE.pop(B['documento'], None)
M.SE[C['documento']] = {'e': 'R', 'c': M.SE[C['documento']]['c'], 'f': M._f(M.HOY)}
g.js("() => lrVivoRefrescar()"); g.espera(3200)
g.mover(card(C) + ' .se-rc', 900); g.espera(2200)
g.tap(card(C) + ' .rc-btn.solelim', despues=1600)
g.mover('#se-causa', 600); g.espera(1500)
g.js("() => closeLayer()"); g.espera(700)

# s7 · cierre
g.marca('s7')
g.js("() => window.scrollTo({top: 0, behavior: 'smooth'})"); g.espera(800)
g.mover('#lr-bar', 900); g.espera(2600)
g.fin()
print(open(f'/home/claude/tut/rec/L03_{FMT}/log.json').read()[:1500])
