# Wraps tcolorbox optional titles in braces so that ']' inside a title (e.g. $[0,1]$) cannot end it early.
import re, sys
pat = re.compile(r'^(\s*\\begin\{(?:defbox|thmbox|methodbox|examplebox|tipbox|notebox|formulabox|matlabcode)\})\[(.*)\]\s*$')
for path in sys.argv[1:]:
    out, changed = [], 0
    for line in open(path).read().split('\n'):
        m = pat.match(line)
        if m and not (m.group(2).startswith('{') and m.group(2).endswith('}')):
            line = f"{m.group(1)}[{{{m.group(2)}}}]"; changed += 1
        out.append(line)
    open(path, 'w').write('\n'.join(out))
    print(path, "titles wrapped:", changed)
