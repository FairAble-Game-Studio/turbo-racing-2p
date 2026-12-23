import re
head=open('head2p.part').read()
three=open('three_fixed.js').read()
g1=open('game1.part').read()
first, rest = g1.split('\n', 1)
print(repr(first))
g1 = rest.split('\n', 1)[1] if rest.startswith('<script>') else rest
parts=[open(f).read() for f in ['netcfg.js','g_a.part','g_b.part','g_c.part','g_d.part','g_e.part']]
out=head+'<script>\n'+three+'\n</script>\n<script>\n'+g1+'\n'+'\n'.join(parts)
open('../index.html','w').write(out)
scripts=re.findall(r'<script>(.*?)</script>',out,re.S)
open('/tmp/check2p.js','w').write(scripts[1])
print(len(out), len(scripts))

for x in scripts[1:]:
    assert '<script>' not in x
open('/tmp/check2p.js','w').write(scripts[1])
