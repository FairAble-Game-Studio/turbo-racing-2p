s=open('g_a.part').read()
s=s.replace("sp.scale.set(4.4, 2.2, 1);","sp.scale.set(3.6, 1.8, 1);")
open('g_a.part','w').write(s)
c=open('g_c.part').read()
old="for (const q of humans) if (q.label) q.label.visible = (q !== p);"
new="for (const q of humans) if (q.label) q.label.visible = (q !== p) && !q.gone && q.label.position.distanceTo(p.cam.position) > 6.5;"
assert old in c
c=c.replace(old,new)
open('g_c.part','w').write(c)
h=open('head2p.part').read()
h=h.replace('</style>', '''  .phud .chip { font-size:11px; padding:0 4px; border-width:2px; border-radius:9px; }
  .phud .badge { font-size:15px; min-width:30px; }
  .phud .lim { width:34px; height:34px; font-size:13px; border-width:2px; }
  .phud .bar { width:40px; height:6px; }
  .phud { gap:2px; }
  .ptoast { font-size:14px; top:34%; }
</style>''',1)
open('head2p.part','w').write(h)
