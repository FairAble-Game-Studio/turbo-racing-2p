h=open('head2p.part').read()
h=h.replace('</style>', '''  body.landscape #flipBtn { top: 50%; bottom: auto; left: 50%; transform: translate(-50%,-50%) rotate(-90deg); font-size: 11px; height: 28px; padding: 0 8px; }
  body.landscape #pauseBtn { bottom: auto; top: calc(50% + 80px); left: 50%; transform: translateX(-50%); height: 28px; font-size: 11px; }
  @media (orientation: landscape) {
    #menu .opts, #menu .bigbtn, #lobby .bigbtn { position: sticky; bottom: 0; z-index: 2; }
    #menu > .panel > div:has(> #btnStart) { position: sticky; bottom: 0; background: rgba(240,249,255,.96); border-radius: 14px; z-index: 3; }
  }
</style>''',1)
open('head2p.part','w').write(h)
