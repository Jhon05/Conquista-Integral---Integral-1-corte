#!/usr/bin/env python3
"""Compile the exact, parameterized TikZ/PGFPlots graphics used by the game.

Each specification is keyed by the question id.  The numerical parameters used
in the statement (functions, interval, number of rectangles, sample rule, etc.)
are declared as TeX macros at the start of each source file.  The resulting SVG
files are self-contained and work offline in GitHub Pages and SCORM.
"""
from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "source"
SVG = ROOT / "svg"
BUILD = ROOT / ".build"

PREAMBLE = r"""\documentclass[tikz,border=2pt]{standalone}
\usepackage[T1]{fontenc}
\usepackage[utf8]{inputenc}
\usepackage{amsmath}
\usepackage{pgfplots}
\pgfplotsset{compat=1.18}
\usepgfplotslibrary{fillbetween}
\usetikzlibrary{arrows.meta,patterns,calc,decorations.pathreplacing}
\definecolor{curveA}{HTML}{1261A0}
\definecolor{curveB}{HTML}{D1495B}
\definecolor{areaA}{HTML}{8ECAE6}
\definecolor{areaB}{HTML}{FFD166}
\definecolor{accent}{HTML}{F28E2B}
\definecolor{gridc}{HTML}{D9E2EC}
\definecolor{textc}{HTML}{263645}
\pgfplotsset{
  gameaxis/.style={
    width=12.6cm,height=7.9cm,
    axis lines=middle,
    axis line style={textc,-{Stealth[length=2.2mm]}},
    tick style={textc},
    tick label style={font=\small,color=textc},
    label style={font=\small,color=textc},
    title style={font=\bfseries\small,color=textc,yshift=1mm},
    grid=both,
    minor tick num=1,
    major grid style={gridc,line width=.35pt},
    minor grid style={gridc!55,line width=.2pt},
    clip=false,
    every axis plot/.append style={line cap=round,line join=round},
    legend style={font=\scriptsize,draw=gridc,fill=white,at={(0.5,-0.16)},anchor=north,legend columns=-1},
  }
}
\begin{document}
"""
POSTAMBLE = "\\end{document}\n"


def axis(options: str, content: str) -> str:
    return rf"""\begin{{tikzpicture}}
\begin{{axis}}[gameaxis,{options}]
{content}
\end{{axis}}
\end{{tikzpicture}}
"""


def macros(**kwargs: object) -> str:
    return "\n".join(rf"\def\{k}{{{v}}}" for k, v in kwargs.items()) + "\n"


def tex(body: str, **params: object) -> str:
    return PREAMBLE + macros(**params) + body + POSTAMBLE


SPECS: dict[str, str] = {}

SPECS["S05"] = tex(axis(
    r"xmin=-.08,xmax=2.18,ymin=-.15,ymax=4.45,xtick={0,.333,.667,1,1.333,1.667,2},xticklabels={$0$,$\frac{2}{6}$,$\frac{4}{6}$,$1$,$\frac{8}{6}$,$\frac{10}{6}$,$2$},ytick={0,1,2,3,4},xlabel={$x$},ylabel={$y$},title={Extremos derechos para $f(x)=x^2$ en $[0,2]$ (esquema $n=6$)}",
    r"""
\addplot[name path=curve,curveA,very thick,domain=0:2,samples=160]{x^2};
\pgfplotsinvokeforeach{1,...,6}{
  \path[fill=areaA!58,draw=curveA!70,line width=.45pt]
    (axis cs:{2*(#1-1)/6},0) rectangle (axis cs:{2*#1/6},{(2*#1/6)^2});
  \fill[curveB] (axis cs:{2*#1/6},{(2*#1/6)^2}) circle[radius=1.35pt];
}
\addplot[curveA,very thick,domain=0:2,samples=160]{x^2};
\node[anchor=west,font=\scriptsize,fill=white,inner sep=2pt] at (axis cs:.08,4.12) {rectángulos tomados en el extremo derecho};
"""), n=6, a=0, b=2, funcion="x^2", regla="derecha")

SPECS["A01"] = tex(axis(
    r"xmin=-.15,xmax=4.25,ymin=-.2,ymax=2.75,xtick={0,4},xticklabels={$a$,$b$},ytick={0,1,2},xlabel={$x$},ylabel={$y$},title={Integral de una función no negativa}",
    r"""
\addplot[name path=f,curveA,very thick,domain=0:4,samples=180]{1.15+.32*x+.42*sin(deg(1.5*x))};
\path[name path=zero] (axis cs:0,0)--(axis cs:4,0);
\addplot[areaA!65] fill between[of=f and zero,soft clip={domain=0:4}];
\addplot[curveA,very thick,domain=0:4,samples=180]{1.15+.32*x+.42*sin(deg(1.5*x))};
\node[font=\small,fill=white,inner sep=2pt] at (axis cs:2,0.55) {región asociada a la integral};
"""), a="a", b="b", condicion="f(x)>=0")

SPECS["A02"] = tex(axis(
    r"xmin=0,xmax=6,ymin=-.25,ymax=3.8,xtick={0,1,2,3,4,5,6},ytick={0,1,2,3},xlabel={$x$},ylabel={$y$},title={$f(x)=3$ en $[1,5]$}",
    r"""
\path[fill=areaA!70,draw=curveA,line width=.8pt] (axis cs:1,0) rectangle (axis cs:5,3);
\addplot[curveA,very thick,domain=0:6]{3};
\draw[accent,very thick,<->] (axis cs:1,-.12)--node[below,font=\scriptsize] {base $=5-1=4$}(axis cs:5,-.12);
\node[font=\small,fill=white,inner sep=2pt] at (axis cs:3,1.55) {base $5-1$ y altura $3$};
"""), a=1, b=5, altura=3, integral=12)

SPECS["A03"] = tex(axis(
    r"xmin=-.15,xmax=3.35,ymin=-2.8,ymax=.8,xtick={0,1,2,3},ytick={-2,-1,0},xlabel={$x$},ylabel={$y$},title={$f(x)=-2$ en $[0,3]$}",
    r"""
\path[fill=curveB!28,draw=curveB,line width=.8pt] (axis cs:0,0) rectangle (axis cs:3,-2);
\addplot[curveB,very thick,domain=0:3]{-2};
\node[font=\small,fill=white,inner sep=2pt] at (axis cs:1.5,-1) {integral firmada negativa};
\node[font=\scriptsize,fill=white,inner sep=2pt] at (axis cs:1.5,-2.42) {área geométrica positiva};
"""), a=0, b=3, altura=-2, integral=-6, area=6)

SPECS["A04"] = tex(axis(
    r"xmin=-.15,xmax=4.3,ymin=-.2,ymax=4.5,xtick={0,1,2,3,4},ytick={0,1,2,3,4},xlabel={$x$},ylabel={$y$},title={$f(x)=x$: 4 rectángulos con extremos izquierdos}",
    r"""
\path[fill=areaA!62,draw=curveA!75,line width=.55pt] (axis cs:0,0) rectangle (axis cs:1,0);
\path[fill=areaA!62,draw=curveA!75,line width=.55pt] (axis cs:1,0) rectangle (axis cs:2,1);
\path[fill=areaA!62,draw=curveA!75,line width=.55pt] (axis cs:2,0) rectangle (axis cs:3,2);
\path[fill=areaA!62,draw=curveA!75,line width=.55pt] (axis cs:3,0) rectangle (axis cs:4,3);
\fill[curveB] (axis cs:0,0) circle[radius=1.5pt];
\fill[curveB] (axis cs:1,1) circle[radius=1.5pt];
\fill[curveB] (axis cs:2,2) circle[radius=1.5pt];
\fill[curveB] (axis cs:3,3) circle[radius=1.5pt];
\addplot[curveA,very thick,domain=0:4]{x};
\node[anchor=west,font=\small,fill=white,inner sep=2pt] at (axis cs:.18,4.12) {alturas en $0,1,2,3$};
"""), a=0, b=4, n=4, regla="izquierda", resultado=6)

SPECS["A05"] = tex(axis(
    r"xmin=-.15,xmax=4.3,ymin=-.2,ymax=4.5,xtick={0,1,2,3,4},ytick={0,1,2,3,4},xlabel={$x$},ylabel={$y$},title={$f(x)=x$: 4 rectángulos con extremos derechos}",
    r"""
\path[fill=areaB!55,draw=accent!85,line width=.55pt] (axis cs:0,0) rectangle (axis cs:1,1);
\path[fill=areaB!55,draw=accent!85,line width=.55pt] (axis cs:1,0) rectangle (axis cs:2,2);
\path[fill=areaB!55,draw=accent!85,line width=.55pt] (axis cs:2,0) rectangle (axis cs:3,3);
\path[fill=areaB!55,draw=accent!85,line width=.55pt] (axis cs:3,0) rectangle (axis cs:4,4);
\fill[curveB] (axis cs:1,1) circle[radius=1.5pt];
\fill[curveB] (axis cs:2,2) circle[radius=1.5pt];
\fill[curveB] (axis cs:3,3) circle[radius=1.5pt];
\fill[curveB] (axis cs:4,4) circle[radius=1.5pt];
\addplot[curveA,very thick,domain=0:4]{x};
\node[anchor=west,font=\small,fill=white,inner sep=2pt] at (axis cs:.18,4.12) {alturas en $1,2,3,4$};
"""), a=0, b=4, n=4, regla="derecha", resultado=10)

SPECS["A06"] = tex(axis(
    r"xmin=-2.25,xmax=2.25,ymin=-2.4,ymax=2.4,xtick={-2,-1,0,1,2},ytick={-2,-1,0,1,2},xlabel={$x$},ylabel={$y$},title={Área geométrica cuando $f$ cambia de signo}",
    r"""
\addplot[name path=f,curveA,very thick,domain=-2:2,samples=220]{x*(1.5-abs(x))};
\path[name path=zero] (axis cs:-2,0)--(axis cs:2,0);
\addplot[areaA!60] fill between[of=f and zero,soft clip={domain=-2:-1.5}];
\addplot[areaB!60] fill between[of=f and zero,soft clip={domain=-1.5:0}];
\addplot[areaA!60] fill between[of=f and zero,soft clip={domain=0:1.5}];
\addplot[areaB!60] fill between[of=f and zero,soft clip={domain=1.5:2}];
\addplot[curveA,very thick,domain=-2:2,samples=220]{x*(1.5-abs(x))};
\node[font=\small,fill=white,inner sep=2pt] at (axis cs:0,2.05) {todas las regiones cuentan con signo positivo};
"""), a=-2, b=2, funcion="x(1.5-|x|)", operacion="integral_abs")

SPECS["A07"] = tex(axis(
    r"xmin=-.3,xmax=10.7,ymin=-.25,ymax=7.2,xtick={0,2,4,6,8,10},ytick={0,2,4,6},xlabel={$t$ (min)},ylabel={$r(t)$ (L/min)},title={Volumen acumulado por una tasa de entrada}",
    r"""
\addplot[name path=r,curveA,very thick,domain=0:10,samples=180]{2.4+.42*x+.7*sin(deg(.8*x))};
\path[name path=zero] (axis cs:0,0)--(axis cs:10,0);
\addplot[areaA!65] fill between[of=r and zero,soft clip={domain=0:10}];
\addplot[curveA,very thick,domain=0:10,samples=180]{2.4+.42*x+.7*sin(deg(.8*x))};
\node[font=\small,fill=white,inner sep=2pt] at (axis cs:5,1.15) {acumulación durante $10$ minutos};
"""), a=0, b=10, unidades_tasa="L/min", unidades_acumulado="L")

SPECS["A08"] = tex(axis(
    r"xmin=-.12,xmax=2.18,ymin=-.2,ymax=4.45,xtick={0,.5,1,1.5,2},ytick={0,1,2,3,4},xlabel={$x$},ylabel={$y$},title={$f(x)=x^2$: dos rectángulos de punto medio}",
    r"""
\path[fill=areaA!65,draw=curveA!70,line width=.6pt] (axis cs:0,0) rectangle (axis cs:1,.25);
\path[fill=areaB!60,draw=accent!80,line width=.6pt] (axis cs:1,0) rectangle (axis cs:2,2.25);
\fill[curveB] (axis cs:.5,.25) circle[radius=1.6pt];
\fill[curveB] (axis cs:1.5,2.25) circle[radius=1.6pt];
\addplot[curveA,very thick,domain=0:2,samples=180]{x^2};
\node[anchor=west,font=\small,fill=white,inner sep=2pt] at (axis cs:.12,4.05) {puntos medios $0.5$ y $1.5$};
"""), a=0, b=2, n=2, regla="punto_medio", puntos="0.5,1.5", resultado=2.5)

SPECS["A09"] = tex(axis(
    r"xmin=-.15,xmax=4.25,ymin=-.2,ymax=4.8,xtick={0,1,2,3,4},ytick={0,1,2,3,4},xlabel={$x$},ylabel={$f(x)$},title={Función creciente con rectángulos de extremos izquierdos}",
    r"""
\pgfplotsinvokeforeach{0,1,2,3}{
  \path[fill=areaA!60,draw=curveA!70,line width=.55pt]
    (axis cs:#1,0) rectangle (axis cs:{#1+1},{.35+.32*#1+.18*#1^2});
  \fill[curveB] (axis cs:#1,{.35+.32*#1+.18*#1^2}) circle[radius=1.45pt];
}
\addplot[curveA,very thick,domain=0:4,samples=180]{.35+.32*x+.18*x^2};
\node[font=\small,fill=white,inner sep=2pt] at (axis cs:2.35,4.25) {rectángulos con extremos izquierdos};
"""), tipo="creciente", regla="izquierda", conclusion="subestimacion")

SPECS["A10"] = tex(axis(
    r"xmin=-.2,xmax=6.35,ymin=-.2,ymax=5.9,xtick={0,1,2,3,4,5,6},xticklabels={$0$,$$,$$,$$,$$,$$,$T$},ytick={0,1,2,3,4,5},xlabel={$t$ (días)},ylabel={$v(t)$ (unid./día)},title={Ventas acumuladas a partir de una tasa positiva}",
    r"""
\addplot[name path=v,curveA,very thick,domain=0:6,samples=180]{1.4+.45*x+.5*sin(deg(1.2*x))};
\path[name path=zero] (axis cs:0,0)--(axis cs:6,0);
\addplot[areaA!65] fill between[of=v and zero,soft clip={domain=0:6}];
\addplot[curveA,very thick,domain=0:6,samples=180]{1.4+.45*x+.5*sin(deg(1.2*x))};
\node[font=\small,fill=white,inner sep=2pt] at (axis cs:3,1.05) {cantidad acumulada durante $[0,T]$};
"""), a=0, b="T", condicion="v(t)>0", unidades="unidades")

SPECS["I05"] = tex(axis(
    r"xmin=-.15,xmax=6.2,ymin=-.2,ymax=4.3,xtick={0,2.4,6},xticklabels={$a$,$c$,$b$},ytick={0,1,2,3,4},xlabel={$x$},ylabel={$f(x)$},title={Aditividad de la integral definida}",
    r"""
\addplot[name path=f,curveA,very thick,domain=0:6,samples=180]{1.2+.35*x+.55*sin(deg(1.15*x))};
\path[name path=zero] (axis cs:0,0)--(axis cs:6,0);
\addplot[areaA!65] fill between[of=f and zero,soft clip={domain=0:2.4}];
\addplot[areaB!60] fill between[of=f and zero,soft clip={domain=2.4:6}];
\addplot[curveA,very thick,domain=0:6,samples=180]{1.2+.35*x+.55*sin(deg(1.15*x))};
\draw[accent,very thick,dashed] (axis cs:2.4,0)--(axis cs:2.4,3.7);
\node[font=\scriptsize,fill=white,inner sep=2pt] at (axis cs:1.2,.65) {$\int_a^c f$};
\node[font=\scriptsize,fill=white,inner sep=2pt] at (axis cs:4.25,.85) {$\int_c^b f$};
\node[font=\small,fill=white,inner sep=2pt] at (axis cs:3,4) {el punto $c$ separa las dos regiones};
"""), a="a", c="c", b="b")

SPECS["I06"] = tex(axis(
    r"xmin=-.2,xmax=3.35,ymin=-.15,ymax=1.35,xtick={0,1.5708,3.1416},xticklabels={$0$,$\frac{\pi}{2}$,$\pi$},ytick={0,.5,1},xlabel={$x$},ylabel={$y$},title={$\int_0^{\pi}\sin x\,dx$}",
    r"""
\addplot[name path=s,curveA,very thick,domain=0:3.14159265,samples=200]{sin(deg(x))};
\path[name path=zero] (axis cs:0,0)--(axis cs:3.14159265,0);
\addplot[areaA!68] fill between[of=s and zero,soft clip={domain=0:3.14159265}];
\addplot[curveA,very thick,domain=0:3.14159265,samples=200]{sin(deg(x))};
\node[font=\small,fill=white,inner sep=2pt] at (axis cs:1.57,.48) {región positiva en $[0,\pi]$};
"""), a=0, b="pi", funcion="sin(x)", resultado=2)

SPECS["I07"] = tex(axis(
    r"xmin=-2.25,xmax=2.25,ymin=-8.8,ymax=8.8,xtick={-2,-1,0,1,2},ytick={-8,-4,0,4,8},xlabel={$x$},ylabel={$y$},title={$x^3$ es impar en el intervalo simétrico $[-2,2]$}",
    r"""
\addplot[name path=f,curveA,very thick,domain=-2:2,samples=220]{x^3};
\path[name path=zero] (axis cs:-2,0)--(axis cs:2,0);
\addplot[curveB!28] fill between[of=f and zero,soft clip={domain=-2:0}];
\addplot[areaA!65] fill between[of=f and zero,soft clip={domain=0:2}];
\addplot[curveA,very thick,domain=-2:2,samples=220]{x^3};
\node[font=\small,fill=white,inner sep=2pt] at (axis cs:-1.25,-2.8) {$-A$};
\node[font=\small,fill=white,inner sep=2pt] at (axis cs:1.25,2.8) {$+A$};
\node[font=\small,fill=white,inner sep=2pt] at (axis cs:0,7.3) {simetría respecto del origen};
"""), a=-2, b=2, funcion="x^3", simetria="impar", resultado=0)

SPECS["I08"] = tex(axis(
    r"xmin=-2.25,xmax=2.25,ymin=-.2,ymax=4.6,xtick={-2,-1,0,1,2},ytick={0,1,2,3,4},xlabel={$x$},ylabel={$y$},title={$x^2$ es par en $[-2,2]$}",
    r"""
\addplot[name path=f,curveA,very thick,domain=-2:2,samples=220]{x^2};
\path[name path=zero] (axis cs:-2,0)--(axis cs:2,0);
\addplot[areaA!55] fill between[of=f and zero,soft clip={domain=-2:0}];
\addplot[areaB!58] fill between[of=f and zero,soft clip={domain=0:2}];
\addplot[curveA,very thick,domain=-2:2,samples=220]{x^2};
\node[font=\small,fill=white,inner sep=2pt] at (axis cs:0,4.2) {dos regiones simétricas iguales};
"""), a=-2, b=2, funcion="x^2", simetria="par", resultado="16/3")

SPECS["I09"] = tex(axis(
    r"xmin=-.15,xmax=6.2,ymin=-.2,ymax=4.5,xtick={0,6},xticklabels={$a$,$b$},ytick={0,1,2,3,4},xlabel={$x$},ylabel={$y$},title={Valor promedio de una función}",
    r"""
\addplot[name path=f,curveA,very thick,domain=0:6,samples=220]{1.2+.45*x+.75*sin(deg(1.25*x))};
\path[name path=zero] (axis cs:0,0)--(axis cs:6,0);
\addplot[areaA!48] fill between[of=f and zero,soft clip={domain=0:6}];
\addplot[curveA,very thick,domain=0:6,samples=220]{1.2+.45*x+.75*sin(deg(1.25*x))};
\addplot[accent,very thick,dashed,domain=0:6]{2.62};
\node[anchor=south west,font=\scriptsize,fill=white,inner sep=2pt] at (axis cs:3.55,2.62) {$f_{\rm prom}$};
"""), a="a", b="b", promedio="integral/(b-a)")

SPECS["I10"] = tex(axis(
    r"xmin=-.25,xmax=5.45,ymin=-1,ymax=33,xtick={0,1,2,3,4,5},ytick={0,10,20,30},xlabel={$q$},ylabel={$C'(q)$},title={$C'(q)=4q+10$: aumento del costo de $q=0$ a $q=5$}",
    r"""
\addplot[name path=c,curveA,very thick,domain=0:5]{4*x+10};
\path[name path=zero] (axis cs:0,0)--(axis cs:5,0);
\addplot[areaA!65] fill between[of=c and zero,soft clip={domain=0:5}];
\addplot[curveA,very thick,domain=0:5]{4*x+10};
\node[font=\small,fill=white,inner sep=2pt] at (axis cs:2.5,9) {$\displaystyle\int_0^5 C^{\prime}(q)\,dq$};
"""), a=0, b=5, funcion="4q+10", resultado=100)

SPECS["C01"] = tex(axis(
    r"xmin=-.15,xmax=2.2,ymin=-.2,ymax=4.45,xtick={0,1,2},ytick={0,1,2,3,4},xlabel={$x$},ylabel={$y$},title={Área entre $y=2x$ y $y=x^2$ en $[0,2]$},legend entries={$y=2x$,$y=x^2$}",
    r"""
\addplot[name path=line,curveB,very thick,domain=0:2]{2*x};
\addplot[name path=parab,curveA,very thick,domain=0:2,samples=180]{x^2};
\addplot[areaB!58] fill between[of=line and parab,soft clip={domain=0:2}];
\addplot[curveB,very thick,domain=0:2]{2*x};
\addplot[curveA,very thick,domain=0:2,samples=180]{x^2};
\fill[textc] (axis cs:0,0) circle[radius=1.4pt] (axis cs:2,4) circle[radius=1.4pt];
\node[font=\small,fill=white,inner sep=2pt] at (axis cs:1,1.6) {región entre ambas curvas};
"""), a=0, b=2, superior="2x", inferior="x^2", resultado="4/3")

SPECS["C02"] = tex(axis(
    r"xmin=-1.35,xmax=2.35,ymin=-.5,ymax=4.65,xtick={-1,0,1,2},ytick={0,1,2,3,4},xlabel={$x$},ylabel={$y$},title={Área encerrada por $y=x+2$ y $y=x^2$},legend entries={$y=x+2$,$y=x^2$}",
    r"""
\addplot[name path=line,curveB,very thick,domain=-1:2]{x+2};
\addplot[name path=parab,curveA,very thick,domain=-1:2,samples=180]{x^2};
\addplot[areaB!58] fill between[of=line and parab,soft clip={domain=-1:2}];
\addplot[curveB,very thick,domain=-1.25:2.25]{x+2};
\addplot[curveA,very thick,domain=-1.25:2.2,samples=180]{x^2};
\fill[textc] (axis cs:-1,1) circle[radius=1.5pt] (axis cs:2,4) circle[radius=1.5pt];
\node[anchor=south east,font=\scriptsize,fill=white,inner sep=2pt] at (axis cs:-1,1) {$(-1,1)$};
\node[anchor=south west,font=\scriptsize,fill=white,inner sep=2pt] at (axis cs:2,4) {$(2,4)$};
\node[font=\small,fill=white,inner sep=2pt] at (axis cs:.55,1.45) {$A$};
"""), a=-1, b=2, superior="x+2", inferior="x^2", resultado="9/2")

SPECS["C03"] = tex(axis(
    r"xmin=-.2,xmax=5.25,ymin=-.2,ymax=5.2,xtick={0,1,2,3,4,5},ytick={0,1,2,3,4,5},xlabel={$x$},ylabel={$y$},title={Tiras verticales en una región entre curvas}",
    r"""
\addplot[curveA,very thick,domain=0:5,samples=180]{2.1+.45*x+.65*sin(deg(.9*x))};
\addplot[curveB,very thick,domain=0:5,samples=180]{.55+.22*x+.18*sin(deg(1.5*x))};
\pgfplotsinvokeforeach{1.0,1.8,2.6,3.4,4.2}{
  \draw[accent,thick]
    (axis cs:#1,{.55+.22*#1+.18*sin(deg(1.5*#1))})--
    (axis cs:#1,{2.1+.45*#1+.65*sin(deg(.9*#1))});
}
\draw[decorate,decoration={brace,amplitude=4pt},accent,thick] (axis cs:2.63,1.27)--node[right=5pt,font=\scriptsize,fill=white,inner sep=1pt] {altura de la tira}(axis cs:2.63,3.88);
\node[font=\small,fill=white,inner sep=2pt] at (axis cs:2.55,4.75) {tiras paralelas al eje $y$};
"""), orientacion="vertical", diferencial="dx", integrando="superior-inferior")

SPECS["C04"] = tex(axis(
    r"xmin=-1.35,xmax=2.35,ymin=-.5,ymax=4.65,xtick={-1,0,1,2},ytick={0,1,2,3,4},xlabel={$x$},ylabel={$y$},title={Dos curvas y sus puntos comunes},legend entries={$y=x+2$,$y=x^2$}",
    r"""
\addplot[curveB,very thick,domain=-1.25:2.25]{x+2};
\addplot[curveA,very thick,domain=-1.25:2.2,samples=180]{x^2};
\fill[accent] (axis cs:-1,1) circle[radius=2pt] (axis cs:2,4) circle[radius=2pt];
\draw[accent,thick,dashed] (axis cs:-1,0)--(axis cs:-1,1);
\draw[accent,thick,dashed] (axis cs:2,0)--(axis cs:2,4);
\node[anchor=south east,font=\scriptsize,fill=white,inner sep=2pt] at (axis cs:-1,1) {$x_1=-1$};
\node[anchor=south west,font=\scriptsize,fill=white,inner sep=2pt] at (axis cs:2,4) {$x_2=2$};
\node[font=\small,fill=white,inner sep=2pt] at (axis cs:.5,.45) {$x^2=x+2$};
"""), curva1="x+2", curva2="x^2", intersecciones="-1,2")

SPECS["C05"] = tex(axis(
    r"xmin=-1.15,xmax=1.15,ymin=-1.25,ymax=1.25,xtick={-1,0,1},ytick={-1,0,1},xlabel={$x$},ylabel={$y$},title={Las curvas cambian de orden en $x=0$},legend entries={$y=x$,$y=x^3$}",
    r"""
\addplot[name path=line,curveB,very thick,domain=-1:1]{x};
\addplot[name path=cube,curveA,very thick,domain=-1:1,samples=200]{x^3};
\addplot[areaA!60] fill between[of=line and cube,soft clip={domain=-1:0}];
\addplot[areaB!60] fill between[of=line and cube,soft clip={domain=0:1}];
\addplot[curveB,very thick,domain=-1:1]{x};
\addplot[curveA,very thick,domain=-1:1,samples=200]{x^3};
\draw[accent,very thick,dashed] (axis cs:0,-1.05)--(axis cs:0,1.05);
\node[font=\scriptsize,fill=white,inner sep=2pt] at (axis cs:-.5,.55) {$x^3>x$};
\node[font=\scriptsize,fill=white,inner sep=2pt] at (axis cs:.5,.55) {$x>x^3$};
\node[font=\small,fill=white,inner sep=2pt] at (axis cs:0,-.95) {punto de cruce $x=0$};
"""), curva1="x", curva2="x^3", punto_cambio=0)

SPECS["C06"] = tex(axis(
    r"xmin=-2.25,xmax=2.25,ymin=-.2,ymax=4.55,xtick={-2,-1,0,1,2},ytick={0,1,2,3,4},xlabel={$x$},ylabel={$y$},title={Área entre $y=4-x^2$ y el eje $x$}",
    r"""
\addplot[name path=p,curveA,very thick,domain=-2:2,samples=220]{4-x^2};
\path[name path=zero] (axis cs:-2,0)--(axis cs:2,0);
\addplot[areaA!66] fill between[of=p and zero,soft clip={domain=-2:2}];
\addplot[curveA,very thick,domain=-2:2,samples=220]{4-x^2};
\fill[textc] (axis cs:-2,0) circle[radius=1.4pt] (axis cs:2,0) circle[radius=1.4pt];
\node[font=\small,fill=white,inner sep=2pt] at (axis cs:0,1.25) {región sobre el eje $x$};
"""), a=-2, b=2, funcion="4-x^2", resultado="32/3")

SPECS["C07"] = tex(axis(
    r"xmin=-.25,xmax=4.45,ymin=-.4,ymax=10.7,xtick={0,1,2,3,4},ytick={0,2,4,6,8,10},xlabel={$q$},ylabel={precio},title={Área entre demanda y oferta en $0\le q\le4$},legend entries={$D(q)=10-q$,$S(q)=2+q$}",
    r"""
\addplot[name path=d,curveB,very thick,domain=0:4]{10-x};
\addplot[name path=s,curveA,very thick,domain=0:4]{2+x};
\addplot[areaB!60] fill between[of=d and s,soft clip={domain=0:4}];
\addplot[curveB,very thick,domain=0:4.3]{10-x};
\addplot[curveA,very thick,domain=0:4.3]{2+x};
\fill[textc] (axis cs:4,6) circle[radius=1.6pt];
\node[anchor=south west,font=\scriptsize,fill=white,inner sep=2pt] at (axis cs:4,6) {$(4,6)$};
\node[font=\small,fill=white,inner sep=2pt] at (axis cs:1.7,5.8) {región entre $D(q)$ y $S(q)$};
"""), a=0, b=4, demanda="10-q", oferta="2+q", resultado=16)

SPECS["C08"] = tex(axis(
    r"xmin=-1.15,xmax=1.15,ymin=-1.25,ymax=1.25,xtick={-1,0,1},ytick={-1,0,1},xlabel={$x$},ylabel={$y$},title={Área total entre $y=x$ y $y=x^3$ en $[-1,1]$},legend entries={$y=x$,$y=x^3$}",
    r"""
\addplot[name path=line,curveB,very thick,domain=-1:1]{x};
\addplot[name path=cube,curveA,very thick,domain=-1:1,samples=220]{x^3};
\addplot[areaA!60] fill between[of=line and cube,soft clip={domain=-1:0}];
\addplot[areaB!60] fill between[of=line and cube,soft clip={domain=0:1}];
\addplot[curveB,very thick,domain=-1:1]{x};
\addplot[curveA,very thick,domain=-1:1,samples=220]{x^3};
\draw[accent,thick,dashed] (axis cs:0,-1.05)--(axis cs:0,1.05);
\node[font=\small,fill=white,inner sep=2pt] at (axis cs:0,.9) {dos regiones simétricas};
"""), a=-1, b=1, curva1="x", curva2="x^3", resultado="1/2")

SPECS["C09"] = tex(axis(
    r"xmin=-.1,xmax=2.15,ymin=-.1,ymax=2.25,xtick={0,.5,1,1.5,2},ytick={0,.5,1,1.5,2},xlabel={$x$},ylabel={$y$},title={Tiras horizontales en una región entre curvas}",
    r"""
\addplot[curveA,very thick,domain=0:2,samples=180] ({x^2/4},x);
\addplot[curveB,very thick,domain=0:2,samples=180] ({2-x/2},x);
\pgfplotsinvokeforeach{.35,.7,1.05,1.4,1.75}{
  \draw[accent,thick] (axis cs:{#1^2/4},#1)--(axis cs:{2-#1/2},#1);
}
\draw[decorate,decoration={brace,amplitude=4pt,mirror},accent,thick] (axis cs:.28,1.05)--node[below=5pt,font=\scriptsize,fill=white,inner sep=1pt] {longitud de la tira}(axis cs:1.475,1.05);
\node[font=\small,fill=white,inner sep=2pt] at (axis cs:1.05,2.05) {tiras paralelas al eje $x$};
"""), orientacion="horizontal", diferencial="dy", izquierda="y^2/4", derecha="2-y/2")

SPECS["C10"] = tex(axis(
    r"xmin=-1.15,xmax=1.15,ymin=-.12,ymax=1.2,xtick={-1,0,1},ytick={0,.5,1},xlabel={$x$},ylabel={$y$},title={Área entre $y=|x|$ y $y=x^2$ en $[-1,1]$},legend entries={$y=|x|$,$y=x^2$}",
    r"""
\addplot[name path=abs,curveB,very thick,domain=-1:1,samples=200]{abs(x)};
\addplot[name path=parab,curveA,very thick,domain=-1:1,samples=200]{x^2};
\addplot[areaB!60] fill between[of=abs and parab,soft clip={domain=-1:1}];
\addplot[curveB,very thick,domain=-1:1,samples=200]{abs(x)};
\addplot[curveA,very thick,domain=-1:1,samples=200]{x^2};
\fill[textc] (axis cs:-1,1) circle[radius=1.4pt] (axis cs:0,0) circle[radius=1.4pt] (axis cs:1,1) circle[radius=1.4pt];
\node[font=\small,fill=white,inner sep=2pt] at (axis cs:0,.78) {dos regiones simétricas};
"""), a=-1, b=1, superior="abs(x)", inferior="x^2", resultado="1/3")


def compile_one(qid: str, source: str) -> None:
    SRC.mkdir(parents=True, exist_ok=True)
    SVG.mkdir(parents=True, exist_ok=True)
    BUILD.mkdir(parents=True, exist_ok=True)
    tex_path = SRC / f"{qid}.tex"
    tex_path.write_text(source, encoding="utf-8")
    work = BUILD / qid
    if work.exists():
        shutil.rmtree(work)
    work.mkdir(parents=True)
    local_tex = work / f"{qid}.tex"
    local_tex.write_text(source, encoding="utf-8")
    subprocess.run(
        ["pdflatex", "-interaction=nonstopmode", "-halt-on-error", local_tex.name],
        cwd=work,
        check=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
    )
    pdf = work / f"{qid}.pdf"
    out_svg = SVG / f"{qid}.svg"
    subprocess.run(["pdftocairo", "-svg", str(pdf), str(out_svg)], check=True)
    # pdftocairo occasionally writes <name>.svg exactly; normalize and add accessibility metadata.
    import re
    text = out_svg.read_text(encoding="utf-8")
    text = text.replace("<svg ", f"<svg role=\"img\" aria-labelledby=\"title-{qid}\" ", 1)
    insert = f"<title id=\"title-{qid}\">Gráfica TikZ parametrizada para la pregunta {qid}</title>"
    text = re.sub(r"(<svg[^>]*>)", lambda m: m.group(1) + "\n" + insert, text, count=1)
    out_svg.write_text(text, encoding="utf-8")


def main() -> None:
    for qid, source in SPECS.items():
        print(f"Compilando {qid}...")
        compile_one(qid, source)
    print(f"Listo: {len(SPECS)} gráficas en {SVG}")


if __name__ == "__main__":
    main()
