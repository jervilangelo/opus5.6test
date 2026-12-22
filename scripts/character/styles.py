"""Three drawing media. Each defines a pen, its fills and its SVG filters."""
import re

class Base:
    passes = 1; overlap = 16; step = 7; fill_wobble = 1.5; inkattr = ''; weight = 0; vary = .25
    def defs(s): return ''

class Newspaper(Base):
    """A: thin dip-pen line, flat spot colour printed slightly off-register on newsprint."""
    key = 'a'; pen = 4.0; wobble = 1.7; wl = 42; taper = 30; vary = .45; inkcol = '#2b2521'; paper = '#f3e9d2'; fill_wobble = 2.5
    pal = dict(skin='#c68f60', hair='#2b2521', tunic='#ecdcb6', trousers='#94765a', burden='#b3a180', patch='#c9b48a', book='#80543a', page='#f8efd8', rope='#d6bf8d', shoe='#86674d')
    def fill(s, a, d, col, off=(4, 3), **k):
        a.raw('<path d="%s" fill="%s" transform="translate(%s %s)" filter="url(#a-print)"/>' % (d, col, *off))
    def defs(s): return '''<filter id="a-print" x="-10%" y="-10%" width="120%" height="120%" color-interpolation-filters="sRGB">
<feTurbulence type="fractalNoise" baseFrequency=".55" numOctaves="2" seed="4" result="n"/>
<feColorMatrix in="n" type="matrix" values="0 0 0 0 .96 0 0 0 0 .92 0 0 0 0 .82 0 0 0 -7 2.5" result="sp"/>
<feComposite in="sp" in2="SourceAlpha" operator="in" result="sp2"/>
<feMerge><feMergeNode in="SourceGraphic"/><feMergeNode in="sp2"/></feMerge></filter>'''

class Storybook(Base):
    """B: sepia pencil searching for the line, watercolour wash with pooled edges, crayon hatching."""
    key = 'b'; pen = 4.2; wobble = 1.5; wl = 60; taper = 34; vary = .3; passes = 2; step = 10; overlap = 46; inkcol = '#4b372a'; paper = '#f5ead3'; fill_wobble = 4
    inkattr = ' filter="url(#b-pencil)"'
    pal = dict(skin='#c58d5c', hair='#38302b', tunic='#dcc598', trousers='#84684f', burden='#a18a66', patch='#8f9474', patch2='#b5795a', book='#6f4731', page='#f7ecd0', rope='#c9ab74', shoe='#6b4f3b')
    def fill(s, a, d, col, shade=None, filt='b-wash', **k):
        a.raw('<g filter="url(#'+filt+')"><path d="%s" fill="%s"/></g>' % (d, col))
    def defs(s): return '''<filter id="b-ink" x="-10%" y="-10%" width="120%" height="120%" color-interpolation-filters="sRGB"><feTurbulence type="fractalNoise" baseFrequency=".02" numOctaves="3" seed="7" result="lo"/><feDisplacementMap in="SourceGraphic" in2="lo" scale="8" xChannelSelector="R" yChannelSelector="G" result="s"/><feColorMatrix in="lo" type="matrix" values="0 0 0 0 .62 0 0 0 0 .53 0 0 0 0 .45 0 0 0 .9 -.4" result="b"/><feComposite in="b" in2="s" operator="in" result="b2"/><feMerge><feMergeNode in="s"/><feMergeNode in="b2"/></feMerge></filter>
<filter id="b-wash" x="-12%" y="-12%" width="124%" height="124%" color-interpolation-filters="sRGB">
<feTurbulence type="fractalNoise" baseFrequency=".018" numOctaves="3" seed="7" result="lo"/>
<feDisplacementMap in="SourceGraphic" in2="lo" scale="11" xChannelSelector="R" yChannelSelector="G" result="s"/>
<feColorMatrix in="s" type="matrix" values=".62 0 0 0 0 0 .56 0 0 0 0 0 .5 0 0 0 0 0 1 0" result="dk"/>
<feMorphology in="s" operator="erode" radius="1.5" result="er"/><feGaussianBlur in="er" stdDeviation="4.5" result="bl"/>
<feComposite in="dk" in2="bl" operator="out" result="edge0"/><feComponentTransfer in="edge0" result="edge"><feFuncA type="linear" slope=".62"/></feComponentTransfer>
<feColorMatrix in="lo" type="matrix" values="0 0 0 0 1 0 0 0 0 .95 0 0 0 0 .82 3.2 0 0 0 -1.38" result="bloom0"/><feComposite in="bloom0" in2="s" operator="in" result="bloom1"/><feComponentTransfer in="bloom1" result="bloom"><feFuncA type="linear" slope=".3"/></feComponentTransfer>
<feTurbulence type="fractalNoise" baseFrequency=".33 .4" numOctaves="3" seed="11" result="hi"/>
<feColorMatrix in="hi" type="matrix" values="0 0 0 0 .3 0 0 0 0 .2 0 0 0 0 .12 0 0 0 3.4 -1.75" result="g0"/><feComposite in="g0" in2="s" operator="in" result="gran0"/><feComponentTransfer in="gran0" result="gran"><feFuncA type="linear" slope=".2"/></feComponentTransfer>
<feMerge><feMergeNode in="s"/><feMergeNode in="bloom"/><feMergeNode in="gran"/><feMergeNode in="edge"/></feMerge></filter>
<filter id="b-pencil" x="-20%" y="-20%" width="140%" height="140%"><feTurbulence type="fractalNoise" baseFrequency=".5" numOctaves="2" seed="3"/>
<feColorMatrix type="matrix" values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -5 3.5" result="m"/><feComposite in="SourceGraphic" in2="m" operator="in"/></filter>
<filter id="b-crayon" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency=".3" numOctaves="2" seed="21"/>
<feColorMatrix type="matrix" values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -9 5" result="m"/><feComposite in="SourceGraphic" in2="m" operator="in"/></filter>'''

class Television(Base):
    """C: confident brush line, thick and thin; opaque cel paint with one dry-brush shadow."""
    key = 'c'; pen = 5.6; wobble = 1.3; wl = 70; taper = 46; vary = .3; weight = .8; overlap = 10; inkcol = '#2a1f1a'; paper = '#f1e4c8'; fill_wobble = 1
    inkattr = ' filter="url(#c-brush)"'
    pal = dict(skin='#bb8152', hair='#2a2320', tunic='#e2cb9b', trousers='#775a45', burden='#957a57', patch='#7d8263', patch2='#a8694a', book='#6d3f2c', page='#f6e9c9', rope='#d3b578', shoe='#543f33')
    def box(s, d):
        n = [float(v) for v in re.findall(r'-?[\d.]+', d)]; x, y = n[::2], n[1::2]; return 'M%.0f %.0fH%.0fV%.0fH%.0fZ' % (min(x) - 40, min(y) - 40, max(x) + 40, max(y) + 40, min(x) - 40)
    def fill(s, a, d, col, shade=(-15, -9), **k):
        i = a.uid(); a.raw('<g filter="url(#c-paint)"><path d="%s" fill="%s"/>' % (d, col))
        if shade: a.raw('<clipPath id="s%s"><path d="%s"/></clipPath><g clip-path="url(#s%s)"><path fill-rule="evenodd" d="%s%s" fill="#5b3420" opacity=".24" filter="url(#c-dry)" transform="translate(%s %s)"/></g>' % (i, d, i, s.box(d), d, *shade))
        a.raw('</g>')
    def defs(s): return '''<filter id="c-brush" x="-20%" y="-20%" width="140%" height="140%"><feTurbulence type="fractalNoise" baseFrequency=".11" numOctaves="2" seed="5" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="3.2" xChannelSelector="R" yChannelSelector="G"/></filter>
<filter id="c-dry" filterUnits="userSpaceOnUse" x="-700" y="-1300" width="1400" height="1500"><feTurbulence type="fractalNoise" baseFrequency=".05 .16" numOctaves="3" seed="9" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="16" xChannelSelector="R" yChannelSelector="G"/></filter>
<filter id="c-paint" x="-10%" y="-10%" width="120%" height="120%" color-interpolation-filters="sRGB"><feTurbulence type="fractalNoise" baseFrequency=".3 .42" numOctaves="3" seed="13" result="n"/>
<feColorMatrix in="n" type="matrix" values="0 0 0 0 .25 0 0 0 0 .14 0 0 0 0 .06 0 0 0 .5 -.225" result="g"/><feComposite in="g" in2="SourceAlpha" operator="in" result="g2"/>
<feMerge><feMergeNode in="SourceGraphic"/><feMergeNode in="g2"/></feMerge></filter>'''

PAPER = '''<filter id="paper" x="0" y="0" width="100%" height="100%" color-interpolation-filters="sRGB"><feTurbulence type="fractalNoise" baseFrequency=".7" numOctaves="3" seed="2" result="n"/>
<feColorMatrix in="n" type="matrix" values="0 0 0 0 .42 0 0 0 0 .32 0 0 0 0 .18 0 0 0 .45 -.2" result="g"/>
<feTurbulence type="fractalNoise" baseFrequency=".006 .009" numOctaves="3" seed="8" result="m"/><feColorMatrix in="m" type="matrix" values="0 0 0 0 .62 0 0 0 0 .46 0 0 0 0 .24 .2 0 0 0 -.08" result="b"/>
<feMerge><feMergeNode in="SourceGraphic"/><feMergeNode in="b"/><feMergeNode in="g"/></feMerge></filter>'''
