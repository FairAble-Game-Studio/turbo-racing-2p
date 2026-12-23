h=open('head2p.part').read()
h=h.replace('</style>', '''  @media (orientation: landscape) {
    #menu .picks .pick { display: flex; align-items: center; justify-content: center; gap: 3px; }
    #menu .picks .pick .ico { font-size: 16px; display: inline; }
    #menu .picks .pick br, #menu .picks .pick small { display: none; }
    #menu .pcard .sec { display: inline-block; }
    #menu .modes .pick { padding: 2px; }
    #menu .modes .pick .ico { font-size: 15px; }
  }
</style>''',1)
open('head2p.part','w').write(h)
