#!/usr/bin/env python3
"""v0 collection: convert a source markdown map to a verbatim-ish .tex chapter (no content change).
Usage: md2tex.py in.md out.tex "Chapter title" source-tag"""
import re, sys
U = {'Δ':r'$\Delta$','η':r'$\eta$','γ':r'$\gamma$','ρ':r'$\rho$','σ':r'$\sigma$','θ':r'$\theta$','π':r'$\pi$','ε':r'$\epsilon$','λ':r'$\lambda$','Λ':r'$\Lambda$','κ':r'$\kappa$','τ':r'$\tau$','μ':r'$\mu$','α':r'$\alpha$','β':r'$\beta$','φ':r'$\phi$','ψ':r'$\psi$','Σ':r'$\Sigma$','ξ':r'$\xi$','ν':r'$\nu$','ω':r'$\omega$','χ':r'$\chi$','δ':r'$\delta$',
 '≤':r'$\le$','≥':r'$\ge$','≲':r'$\lesssim$','≳':r'$\gtrsim$','≈':r'$\approx$','≠':r'$\ne$','×':r'$\times$','±':r'$\pm$','→':r'$\to$','←':r'$\leftarrow$','↔':r'$\leftrightarrow$','⇔':r'$\Leftrightarrow$','⇒':r'$\Rightarrow$','−':'-','–':'--','—':'---','’':"'",'‘':"`",'“':"``",'”':"''",'…':'...','√':r'$\surd$','∞':r'$\infty$','·':r'$\cdot$','⊗':r'$\otimes$','⊥':r'$\perp$','∈':r'$\in$','∑':r'$\sum$','∩':r'$\cap$','∪':r'$\cup$','°':r'$^\circ$','²':r'$^2$','³':r'$^3$','½':'1/2','ħ':r'$\hbar$','†':r'$^\dagger$','⟨':r'$\langle$','⟩':r'$\rangle$','′':"'",'µ':r'$\mu$','⁻':r'$^-$','¹':r'$^1$','⁶':r'$^6$','⁹':r'$^9$','ℓ':r'$\ell$','∝':r'$\propto$','∼':r'$\sim$','\u00a0':' ','\u202f':' ','é':r"\'e",'è':r'\`e','ö':r'\"o','ü':r'\"u','í':r"\'i"}
ESC = {'\\':r'\textbackslash{}','{':r'\{','}':r'\}','$':r'\$','&':r'\&','#':r'\#','_':r'\_','%':r'\%','~':r'\textasciitilde{}','^':r'\textasciicircum{}','<':r'\textless{}','>':r'\textgreater{}','|':r'\textbar{}'}
def esc(t):
    out=[]
    for ch in t:
        if ch in ESC: out.append(ESC[ch])
        elif ord(ch)<128: out.append(ch)
        elif ch in U: out.append(U[ch])
        else: out.append(r'{\small[U+%04X]}'%ord(ch))
    t=''.join(out)
    t=re.sub(r'\*\*(.+?)\*\*',r'\\textbf{\1}',t)
    return re.sub(r'([/,;:=+\-])(?=\S)',r'\1\\allowbreak{}',t) if False else t
def main(src,dst,title,tag):
    L=open(src,encoding='utf-8').read().split('\n'); o=[r'\chapter{%s}'%esc(title), r'\noindent\textit{Verbatim collection (v0) of source \texttt{%s}; content unchanged, formatting only. Superseded by the polished chapters of the map; kept for traceability.}\par\medskip'%esc(tag), r'\begingroup\footnotesize\sloppy\raggedright']
    for ln in L:
        m=re.match(r'^(#+)\s*(.*)',ln)
        if m:
            lvl=len(m.group(1)); cmd='section*' if lvl<=2 else 'subsection*'
            o.append(r'\%s{%s}'%(cmd,esc(m.group(2)[:300])))
            if len(m.group(2))>300: o.append(esc(m.group(2)[300:])+r'\par')
        elif ln.strip()=='' : o.append('')
        else: o.append(esc(ln)+r'\par')
    o.append(r'\endgroup'); open(dst,'w').write('\n'.join(o)+'\n')
if __name__=='__main__': main(*sys.argv[1:5])
