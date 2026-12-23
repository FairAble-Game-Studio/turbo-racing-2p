c=open('g_e.part').read()
old="""  for (const d of [1, 2]) { const p = localByDev(d); const bd"""
assert old in c
c=c.replace("function renderMenu() {\n  for (const d of [1, 2]) {", "function updateBadges() {\n  for (const d of [1, 2]) {",1)
c=c.replace("function updateBadges() {", "function updateBadges() {",1)
# close: updateBadges ends before picks; add call in renderMenu
i=c.find("function updateBadges() {")
j=c.find("\n", i)
line_end=j
# insert call after renderMenu definition line
c=c.replace("function renderMenu() {", "function renderMenu() {\n  updateBadges();",1)
open('g_e.part','w').write(c)
b=open('g_b.part').read()
b=b.replace("  applyLayoutClasses();\n}\nfunction goMenu()", "  applyLayoutClasses();\n  updateBadges();\n}\nfunction goMenu()",1)
open('g_b.part','w').write(b)
