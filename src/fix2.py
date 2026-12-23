h=open('head2p.part').read()
h=h.replace('</style>', '''  body.portrait .half1 .phud { top: 42px; }
  body.portrait #pauseBtn { left: 6px; right: auto; top: calc(50% + 6px); }
  body.landscape #flipBtn { top: auto; bottom: 8px; left: calc(50% - 112px); transform: translateX(-50%); }
  body.landscape #pauseBtn { bottom: 8px; left: calc(50% + 52px); }
  @media (orientation: landscape) {
    #menu .panel { max-height: 98vh; }
    #menu .ptitle { font-size: 14px; }
    #menu .pick .ico { font-size: 15px; }
    #menu .sec { font-size: 11px; }
    #menu h1 { font-size: 18px; } #menu h1 small { font-size: 11px; }
    #menu .tab { padding: 2px; font-size: 12px; }
    #menu .opt { padding: 2px 8px; font-size: 11px; }
    #menu .bigbtn { font-size: 16px; padding: 3px 18px; }
    #menu .pcard { padding: 2px 4px 3px; }
  }
</style>''',1)
open('head2p.part','w').write(h)
# dynamic badges
c=open('g_e.part').read()
c=c.replace("function renderMenu() {", "function renderMenu() {\n  for (const d of [1, 2]) { const p = localByDev(d); const bd = document.querySelector('.half' + d + ' .badge'); if (bd && p) bd.textContent = 'P' + p.slot; const tg = document.querySelector('.half' + d + ' .tag'); if (tg && p) tg.textContent = 'P' + p.slot + (p.slot === 2 ? ' 🟡' : ''); }",1)
open('g_e.part','w').write(c)
