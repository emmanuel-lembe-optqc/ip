#!/usr/bin/env python3
"""Typeset a superseded bilingual memo (Markdown, EN/JP) for lualatex, content unchanged.
Usage: memo2tex_cjk.py in.md out.tex "Title" "superseded-by text"
Every page carries SUPERSEDED (with the superseding document) and the CONFIDENTIAL / IP footer. No translation."""
import re, sys
ESC={'\\':r'\textbackslash{}','{':r'\{','}':r'\}','$':r'\$','&':r'\&','#':r'\#','_':r'\_','%':r'\%','~':r'\textasciitilde{}','^':r'\textasciicircum{}'}
CJK=re.compile(r'([\u3000-\u30ff\u3400-\u9fff\uff00-\uffef])')
def esc(t):
    t=''.join(ESC.get(c,c) for c in t)
    t=re.sub(r'\*\*(.+?)\*\*',r'\\textbf{\1}',t)
    t=re.sub(r'`([^`]+)`',r'\\texttt{\1}',t)
    return CJK.sub(r'\1\\hspace{0pt}',t)
def main(src,dst,title,sup):
    L=open(src,encoding='utf-8').read().split('\n')
    o=[r'\documentclass[10pt,a4paper]{article}',r'\usepackage{fontspec}',
       r'\directlua{luaotfload.add_fallback("jpfb",{"Droid Sans Fallback:mode=node;"})}',
       r'\setmainfont{DejaVu Serif}[RawFeature={fallback=jpfb}]',r'\setmonofont{DejaVu Sans Mono}[Scale=0.85,RawFeature={fallback=jpfb}]',
       r'\usepackage[a4paper,margin=22mm,top=40mm,bottom=26mm,headheight=42pt,headsep=8pt]{geometry}',r'\usepackage{fancyhdr,xcolor}',r'\pagestyle{fancy}\fancyhf{}',
       r'\fancyhead[C]{\color{red}\bfseries SUPERSEDED --- superseded by '+esc(sup)+'}',
       r'\fancyfoot[L]{\small\textbf{CONFIDENTIAL / IP --- internal, company only. Do not forward.}}\fancyfoot[R]{\small\thepage}',
       r'\renewcommand{\headrulewidth}{0.3pt}\renewcommand{\footrulewidth}{0.3pt}',r'\setlength{\parindent}{0pt}\setlength{\parskip}{4pt}',
       r'\begin{document}\sloppy',r'{\Large\bfseries '+esc(title)+r'}\par',
       r'\textit{Typeset 2026-12-21 from the unmodified Markdown file of this repository (content unchanged, no translation). SUPERSEDED: not to be forwarded; its numbers are void per its own annotation.}\par\medskip']
    for ln in L:
        s=ln.rstrip()
        if not s: o.append(''); continue
        m=re.match(r'^(#+)\s+(.*)',s)
        if m:
            lvl=len(m.group(1)); cmd={1:r'\section*',2:r'\subsection*'}.get(lvl,r'\paragraph*')
            o.append(cmd+'{'+esc(m.group(2))+'}'); continue
        if s.startswith('|'):
            o.append(r'{\ttfamily\footnotesize '+esc(s)+r'}\par'); continue
        if s.startswith('> '): s=s[2:]
        m=re.match(r'^(\s*)([-*]|\d+\.)\s+(.*)',s)
        if m: o.append(r'\hangindent=1.5em\hangafter=1 '+('\\quad '*(len(m.group(1))//2))+esc(m.group(2) if m.group(2)[0].isdigit() else '--')+' '+esc(m.group(3))+r'\par'); continue
        o.append(esc(s))
    o.append(r'\end{document}')
    open(dst,'w',encoding='utf-8').write('\n'.join(o)+'\n')
if __name__=='__main__': main(*sys.argv[1:5])
