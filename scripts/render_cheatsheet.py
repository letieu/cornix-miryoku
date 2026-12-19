#!/usr/bin/env python3
"""Draw images/cornix-zmk-cheatsheet.png from the current ZMK keymap."""

import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT/'scripts'))
import render_board as rb

W,H=3400,3838
OUTER=70
GAP_X=60
ROWS_GAP=32
PANEL_W=1600
PANEL_H=690
START_Y=190
ROWS_Y=[START_Y+i*(PANEL_H+ROWS_GAP) for i in range(5)]

BG='#F1EFE9'
INK='#1F2430'
MUTED='#5D6676'
CARD='#FFFEFB'
CARD_EDGE='#D8D4CA'
CASE_TOP='#343B49'
CASE_BOTTOM='#202531'
LEGEND_DIM='#7B8494'

LAYER_NAMES=['BASE','EXTRA','TAP','BUTTON','NAV','MOUSE','MEDIA','NUM','SYM','FUN']
LAYER_SHORT={'BASE':'BASE','EXTRA':'EXTRA','TAP':'TAP','BUTTON':'BTN','NAV':'NAV','MOUSE':'MOUSE','MEDIA':'MEDIA','NUM':'NUM','SYM':'SYM','FUN':'FUN'}
LAYER_BADGE={'BASE':'BASE','EXTRA':'EXTRA','TAP':'TAP','BUTTON':'BUTTON','NAV':'NAV','MOUSE':'MOUSE','MEDIA':'MEDIA','NUM':'NUM','SYM':'SYM','FUN':'FUN'}
COLORS={
 'BASE':'#4F46E5','EXTRA':'#64748B','TAP':'#0D9488','BUTTON':'#475569',
 'NAV':'#2563EB','MOUSE':'#0891B2','MEDIA':'#7C3AED','NUM':'#D97706',
 'SYM':'#059669','FUN':'#E11D48',
}
MOD_BADGE={'LCTL':'CTRL','LALT':'ALT','LGUI':'CMD','LSFT':'SHIFT','RCTL':'CTRL','RALT':'ALT','RGUI':'CMD','RSFT':'SHIFT'}
MOD_PREFIX={'LCTL':'⌃','LALT':'⌥','LGUI':'⌘','LSFT':'⇧','RCTL':'⌃','RALT':'⌥','RGUI':'⌘','RSFT':'⇧'}
ARROW={'LEFT':'←','RIGHT':'→','UP':'↑','DOWN':'↓'}
BASE_NAMES={
 'SPACE':'Spc','BSPC':'Bksp','RET':'Enter','ESC':'Esc','DEL':'Del','TAB':'Tab',
 'LEFT':'←','RIGHT':'→','UP':'↑','DOWN':'↓','HOME':'Home','END':'End','PG_UP':'PgUp','PG_DN':'PgDn','INS':'Ins',
 'COMMA':',','DOT':'.','SLASH':'/','SEMI':';','SQT':"'",'GRAVE':'`','EQUAL':'=','MINUS':'-','BSLH':'\\',
 'LBKT':'[','RBKT':']','LBRC':'{','RBRC':'}',
 'K_APP':'App','PSCRN':'PrtSc','SCROLLLOCK':'ScrLk','PAUSE_BREAK':'Pause',
 'C_MUTE':'Mute','C_VOL_DN':'Vol−','C_VOL_UP':'Vol+','C_PREV':'Prev','C_NEXT':'Next','C_STOP':'Stop','C_PLAY_PAUSE':'Play',
}
SHIFT_SYMS={'N1':'!','N2':'@','N3':'#','N4':'$','N5':'%','N6':'^','N7':'&','N8':'*','N9':'(','N0':')',
 'MINUS':'_','EQUAL':'+','GRAVE':'~','BSLH':'|','SEMI':':','COMMA':'<','DOT':'>','SLASH':'?','LBKT':'{','RBKT':'}','SQT':'"'}
SHIFT_PLAIN={'N1':'1','N2':'2','N3':'3','N4':'4','N5':'5','N6':'6','N7':'7','N8':'8','N9':'9','N0':'0','MINUS':'-','EQUAL':'=','GRAVE':'`','BSLH':'\\','SEMI':';','COMMA':',','DOT':'.','SLASH':'/'}

def code_label(expr, allow_symbol=True):
    """Render a ZMK keycode expression and return (label, prefix_mods)."""
    expr=expr.strip()
    if allow_symbol and expr.startswith('LS(') and expr.endswith(')'):
        inner=expr[3:-1]
        if inner in SHIFT_SYMS: return SHIFT_SYMS[inner], ''
    m=re.fullmatch(r'(LG|LC|LA|LS)\((.*)\)',expr)
    if m:
        outer,inner=m.group(1),m.group(2)
        # nested modifiers e.g. LG(LS(N4)), LG(LS(Z))
        prefix=''
        cur=expr
        while True:
            mm=re.fullmatch(r'(LG|LC|LA|LS)\((.*)\)',cur)
            if not mm: break
            prefix += {'LG':'⌘','LC':'⌃','LA':'⌥','LS':'⇧'}[mm.group(1)]
            cur=mm.group(2)
        if cur in BASE_NAMES:
            base=BASE_NAMES[cur]
        elif cur.startswith('N') and cur[1:].isdigit():
            base=cur[1:]
        elif len(cur)==1:
            base=cur
        else:
            base=cur
        return prefix+base, prefix
    if expr in BASE_NAMES:
        return BASE_NAMES[expr], ''
    if expr.startswith('N') and expr[1:].isdigit():
        return expr[1:], ''
    if re.fullmatch(r'F\d{1,2}',expr):
        return expr, ''
    if len(expr)==1:
        return expr, ''
    return expr.replace('_',' '), ''


def label_token(tok):
    """Return (main, badge, color, kind) for a ZMK binding token."""
    tok=' '.join(tok.split())
    if tok=='&none':
        return ('','', '', 'unused')
    if tok=='&bootloader':
        return ('BOOT','FIRMWARE','#B91C1C','boot')
    if tok=='&ind_bat':
        return ('BAT','LED','#0F766E','indicator')
    if tok=='&ind_con':
        return ('LINK','LED','#0F766E','indicator')
    if tok.startswith('&kp '):
        label,_=code_label(tok[4:])
        return (label,'','', 'normal')
    m=re.fullmatch(r'&(hml|hmr) (\w+) (\w+)',tok)
    if m:
        mod=m.group(2); key=m.group(3)
        main,_=code_label(key)
        return (main,MOD_BADGE.get(mod,mod),'#475569','mod')
    m=re.fullmatch(r'&lt (\d+) (\w+)',tok)
    if m:
        layer=LAYER_NAMES[int(m.group(1))]
        main,_=code_label(m.group(2))
        return (main,LAYER_BADGE[layer],COLORS[layer],'layer')
    m=re.fullmatch(r'&to (\d+)',tok)
    if m:
        layer=LAYER_NAMES[int(m.group(1))]
        return (LAYER_SHORT[layer],'GO',COLORS[layer],'to')
    m=re.fullmatch(r'&mkp MB([123])',tok)
    if m:
        return ({'1':'L','2':'R','3':'M'}[m.group(1)],'CLICK','#334155','mouse')
    m=re.fullmatch(r'&mmv MOVE_(LEFT|RIGHT|UP|DOWN)',tok)
    if m:
        return (ARROW[m.group(1)],'MOVE','#2563EB','mouse')
    m=re.fullmatch(r'&msc SCRL_(LEFT|RIGHT|UP|DOWN)',tok)
    if m:
        return (ARROW[m.group(1)],'SCROLL','#0E7490','mouse')
    m=re.fullmatch(r'&bt BT_SEL (\d+)',tok)
    if m:
        return ('BT '+m.group(1),'PROFILE','#0369A1','bt')
    m=re.fullmatch(r'&mo (\d+)',tok)
    if m:
        layer=LAYER_NAMES[int(m.group(1))]
        return (layer,'HOLD',COLORS[layer],'layer')
    if tok=='&caps_word':
        return ('CAPS','WORD','#475569','normal')
    return (tok.replace('&',''),'','', 'normal')

HEADER=(ROOT/'config/includes/miryoku_keys.h').read_text()

def parse_layers():
    out={}
    for name in LAYER_NAMES:
        m=re.search(rf'#define MIRYOKU_LAYER_{name} ((?:.*\\\n)*.*)',HEADER)
        if not m: raise SystemExit('missing layer '+name)
        vals=[x.strip() for x in m.group(1).replace('\\\n',' ').split(',')]
        posmap=['A00']+[f'K{i:02d}' for i in range(0,5)]+[f'K{i:02d}' for i in range(5,10)]+['A01']
        posmap += ['A02']+[f'K{i:02d}' for i in range(10,15)]+[f'K{i:02d}' for i in range(15,20)]+['A03']
        posmap += ['A04']+[f'K{i:02d}' for i in range(20,25)]+['A06','A07']+[f'K{i:02d}' for i in range(25,30)]+['A05']
        posmap += ['A08','A09','A10','XXX','K32','K33','K35','K36','XXX','A11','A12','A13']
        cells=[(0,c) for c in range(6)]+[(4,5-c) for c in range(6)]+[(1,c) for c in range(6)]+[(5,5-c) for c in range(6)]+[(2,c) for c in range(6)]+[(2,6),(5,6)]+[(6,5-c) for c in range(6)]+[(3,c) for c in range(3)]+[(3,c) for c in range(3,6)]+[(7,c) for c in (5,4,3)]+[(7,c) for c in (2,1,0)]
        grid={}
        for tag,cell in zip(posmap,cells):
            if tag=='XXX': tok='&none'
            elif tag.startswith('K'): tok=vals[int(tag[1:])]
            else: tok=vals[40+int(tag[1:])]
            grid[cell]=label_token(tok)
        out[name]=grid
    return out

EFFECTIVE=parse_layers()
ACTIVE_THUMBS={(3,4),(3,5),(7,5),(7,4)}
DISABLED_THUMBS={(3,3),(7,3)}
MOVED={
 'NAV':{(0,5),(4,3),(5,1)},
 'MOUSE':{(5,1)},
 'MEDIA':{(4,5)},
 'NUM':{(4,5)},
 'SYM':{(4,5)},
}
PANELS=[
 ('BASE','default layer'),
 ('NAV','hold Space  ·  I = Tab  ·  top-inner = MOUSE  ·  pinkie = Del/FUN'),
 ('MOUSE','hold Space, then hold the left top-inner key'),
 ('NUM','hold Backspace'),
 ('SYM','hold Enter'),
 ('FUN','hold Space, then hold the right pinkie key'),
 ('MEDIA','hold Esc'),
 ('BUTTON','hold Z or / on BASE'),
 ('TAP','flat tap layer · layer 2'),
]

DEFS='''<defs>
 <linearGradient id="caseGrad" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient>
 <linearGradient id="capGrad" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#EAECEF"/></linearGradient>
 <linearGradient id="goldGrad" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFF9E8"/><stop offset="1" stop-color="#FFE8B5"/></linearGradient>
 <linearGradient id="unusedGrad" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#DDE1E7"/><stop offset="1" stop-color="#CFD5DD"/></linearGradient>
 <linearGradient id="bootGrad" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FEE2E2"/><stop offset="1" stop-color="#FECACA"/></linearGradient>
 <pattern id="offPat" width="0.18" height="0.18" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
   <rect width="0.18" height="0.18" fill="#293140"/><rect width="0.06" height="0.18" fill="#3B4558"/>
 </pattern>
 <filter id="capShadow" x="-20%%" y="-20%%" width="140%%" height="140%%"><feDropShadow dx="0" dy="0.035" stdDeviation="0.028" flood-color="#000" flood-opacity="0.26"/></filter>
 <filter id="cardShadow" x="-5%%" y="-5%%" width="110%%" height="115%%"><feDropShadow dx="0" dy="7" stdDeviation="10" flood-color="#1F2430" flood-opacity="0.12"/></filter>
</defs>'''%(CASE_TOP,CASE_BOTTOM)

def esc(s):
    return (s.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;'))

def cap_svg(k, info, layer):
    r,c=k['row'],k['col']
    main,badge,bcol,kind=info
    is_off=(r,c) in DISABLED_THUMBS
    is_active=(r,c) in ACTIVE_THUMBS
    is_moved=(r,c) in MOVED.get(layer,set())
    i=0.055
    x,y=k['x']+k['dx']+i,k['y']+i
    s=1-2*i
    rot=f' transform="rotate({k["r"]:g} {k["rx"]:g} {k["ry"]:g})"' if 'r' in k else ''
    cx,cy=x+s/2,y+s/2
    if is_off:
        fill='url(#offPat)'; edge='#4B5568'; sw=0.02
    elif kind=='unused':
        fill='url(#unusedGrad)'; edge='#C2C9D3'; sw=0.014
    elif kind=='boot':
        fill='url(#bootGrad)'; edge='#DC2626'; sw=0.035
    elif is_moved:
        fill='url(#goldGrad)'; edge='#D97706'; sw=0.06
    else:
        fill='url(#capGrad)'; edge='#C6CBD4'; sw=0.016
    if is_active: edge='#2563EB'; sw=max(sw,0.045)
    parts=[f'<g{rot}>',
      f'<rect x="{x:.4f}" y="{y:.4f}" width="{s:.4f}" height="{s:.4f}" rx="0.155" fill="{fill}" stroke="{edge}" stroke-width="{sw:.3f}"/>']
    if is_off:
        parts.append(f'<text x="{cx:.4f}" y="{cy+0.02:.4f}" class="off">OFF</text>')
        parts.append('</g>')
        return ''.join(parts)
    if (r,c)==(2,6):
        main,badge,bcol='Mute','ENC','#334155'
    elif (r,c)==(5,6):
        main,badge,bcol='M3','ENC','#334155'
    if not main:
        # small dot for truly unused physical caps
        if kind=='unused':
            parts.append(f'<circle cx="{cx:.4f}" cy="{cy:.4f}" r="0.018" fill="#AAB1BC"/>')
        parts.append('</g>')
        return ''.join(parts)
    if badge:
        fsize=0.142
        bw=max(0.32,len(badge)*0.09+0.14)
        bh=0.235
        by=cy-0.355
        bx=cx-bw/2
        parts.append(f'<rect x="{bx:.4f}" y="{by:.4f}" width="{bw:.4f}" height="{bh:.4f}" rx="0.105" fill="{bcol}"/>')
        parts.append(f'<text x="{cx:.4f}" y="{by+bh/2+0.008:.4f}" class="badge">{esc(badge)}</text>')
        my=cy+0.145
    else:
        my=cy+0.025
    n=len(main)
    if n<=1: fs=0.39
    elif n==2: fs=0.33
    elif n==3: fs=0.265
    elif n==4: fs=0.215
    elif n==5: fs=0.18
    else: fs=0.155
    parts.append(f'<text x="{cx:.4f}" y="{my:.4f}" class="main" style="font-size:{fs}px">{esc(main)}</text>')
    parts.append('</g>')
    return ''.join(parts)

def panel(layer, subtitle, x, y, w, h, keys):
    accent=COLORS[layer]
    grid=EFFECTIVE[layer]
    info_layers=grid
    unit=(w-48)/16.75
    kb_w=16.75*unit; kb_h=6.344*unit
    tx=x+(w-kb_w)/2 + 0.55*unit
    ty=y+76+0.55*unit
    out=[]
    out.append(f'<g filter="url(#cardShadow)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="24" fill="{CARD}" stroke="{CARD_EDGE}" stroke-width="2"/></g>')
    out.append(f'<rect x="{x+30}" y="{y+24}" width="8" height="42" rx="4" fill="{accent}"/>')
    out.append(f'<text x="{x+52}" y="{y+54}" class="ptitle" fill="{INK}">{layer} <tspan class="psub">— {esc(subtitle)}</tspan></text>')
    # layer number chip
    idx=LAYER_NAMES.index(layer)
    chip_w=108
    cx=x+w-30-chip_w
    out.append(f'<rect x="{cx}" y="{y+23}" width="{chip_w}" height="42" rx="21" fill="{accent}" fill-opacity="0.12"/>')
    out.append(f'<text x="{cx+chip_w/2}" y="{y+50}" class="chip" fill="{accent}">LAYER {idx}</text>')
    # keyboard group
    out.append(f'<g transform="translate({tx:.3f} {ty:.3f}) scale({unit:.5f})">')
    # case slabs
    left=rb.half_bounds(keys,False); right=rb.half_bounds(keys,True)
    for b in (left,right):
        bx,by,bx1,by1=b
        out.append(f'<rect x="{bx:.4f}" y="{by:.4f}" width="{bx1-bx:.4f}" height="{by1-by:.4f}" rx="0.30" fill="url(#caseGrad)"/>')
        out.append(f'<rect x="{bx+0.1:.4f}" y="{by+0.1:.4f}" width="{bx1-bx-0.2:.4f}" height="{by1-by-0.2:.4f}" rx="0.22" fill="none" stroke="#FFFFFF" stroke-opacity="0.08" stroke-width="0.016"/>')
        for sx,sy in ((bx+0.18,by+0.18),(bx1-0.18,by+0.18),(bx+0.18,by1-0.18),(bx1-0.18,by1-0.18)):
            out.append(f'<circle cx="{sx:.4f}" cy="{sy:.4f}" r="0.045" fill="#0B1020" fill-opacity="0.75"/>')
    out.append('<g filter="url(#capShadow)">')
    for k in keys:
        info=info_layers.get((k['row'],k['col']),('','','','unused'))
        out.append(cap_svg(k,info,layer))
    out.append('</g></g>')
    return ''.join(out)

def guide_card(x,y,w,h):
    out=[f'<g filter="url(#cardShadow)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="24" fill="{CARD}" stroke="{CARD_EDGE}" stroke-width="2"/></g>']
    x0=x+48
    out.append(f'<rect x="{x+30}" y="{y+24}" width="8" height="42" rx="4" fill="#111827"/>')
    out.append(f'<text x="{x+52}" y="{y+57}" class="gtitle">START HERE</text>')
    out.append(f'<text x="{x+340}" y="{y+55}" class="psub">two thumbs per side · no thumb chords · Esc is one direct tap</text>')
    # left: hold map
    out.append(f'<text x="{x0}" y="{y+140}" class="gh">Hold a thumb for its layer</text>')
    boxes=[('Esc','MEDIA','#7C3AED'),('Space','NAV','#2563EB'),('Enter','SYM','#059669'),('Bksp','NUM','#D97706')]
    bw,bh=322,70
    for i,(key,lay,col) in enumerate(boxes):
        bx=x0+(i%2)*(bw+22); by=y+166+(i//2)*(bh+18)
        out.append(f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="14" fill="#F7F8FA" stroke="#D5DAE2" stroke-width="2"/>')
        out.append(f'<rect x="{bx+12}" y="{by+13}" width="120" height="44" rx="11" fill="#1F2937"/>')
        fs=24 if len(key)<=3 else 20
        out.append(f'<text x="{bx+72}" y="{by+41}" class="chipkey" style="font-size:{fs}px">{key}</text>')
        out.append(f'<text x="{bx+150}" y="{by+42}" class="holdword">hold</text>')
        out.append(f'<rect x="{bx+205}" y="{by+16}" width="104" height="38" rx="19" fill="{col}"/>')
        out.append(f'<text x="{bx+257}" y="{by+42}" class="pillwhite">{lay}</text>')
    # left footer lines
    out.append(f'<text x="{x0}" y="{y+360}" class="note"><tspan class="notelead">Vim:</tspan> Esc is one direct tap on the left center thumb.</text>')
    out.append(f'<text x="{x0}" y="{y+398}" class="note"><tspan class="notelead">Tab:</tspan> hold NAV (Space) + I.</text>')
    out.append(f'<text x="{x0}" y="{y+436}" class="note"><tspan class="notelead">Neovim brackets:</tspan> J+K = [   ·   K+L = ]</text>')
    # right inset
    rx=x0+715; rw=w-715-95
    out.append(f'<rect x="{rx}" y="{y+118}" width="{rw}" height="360" rx="18" fill="#F3F6FB" stroke="#C9D5E6" stroke-width="2"/>')
    out.append(f'<text x="{rx+28}" y="{y+158}" class="gh2">Hold Space (NAV), then press:</text>')
    rows=[
      ('I key','right top row','→ <tspan class="rbold">Tab</tspan>','#1F2937'),
      ('Left top-inner key','the T key spot','hold <tspan class="rbold" fill="#0891B2">MOUSE</tspan>','#0891B2'),
      ("Right pinkie key","the ' key spot",'tap <tspan class="rbold">Del</tspan>  ·  hold <tspan class="rbold" fill="#E11D48">FUN</tspan>','#E11D48'),
    ]
    yy=y+203
    for main,spot,sub,col in rows:
        out.append(f'<circle cx="{rx+38}" cy="{yy-9}" r="5" fill="{col}"/>')
        out.append(f'<text x="{rx+58}" y="{yy}" class="rline"><tspan class="rbold">{main}</tspan>  <tspan class="rdim">({spot})</tspan></text>')
        out.append(f'<text x="{rx+58}" y="{yy+31}" class="rsub">{sub}</text>')
        yy+=78
    out.append(f'<text x="{rx+28}" y="{y+448}" class="rsmall">MOUSE and FUN stay active while held; release to return.</text>')
    # legend divider
    out.append(f'<line x1="{x0}" y1="{y+548}" x2="{x+w-48}" y2="{y+548}" stroke="#D8D4CA" stroke-width="2"/>')
    # legend items
    ly=y+589
    # colored pill
    lx=x0
    out.append(f'<rect x="{lx}" y="{ly-17}" width="88" height="30" rx="15" fill="#334155"/>')
    out.append(f'<text x="{lx+44}" y="{ly+4}" class="legpill">NAV</text>')
    out.append(f'<text x="{lx+102}" y="{ly+5}" class="legend">badge = hold layer / modifier</text>')
    lx+=430
    out.append(f'<rect x="{lx}" y="{ly-21}" width="38" height="38" rx="8" fill="#FFFFFF" stroke="#2563EB" stroke-width="4"/>')
    out.append(f'<text x="{lx+52}" y="{ly+5}" class="legend">active thumb</text>')
    lx+=240
    out.append(f'<rect x="{lx}" y="{ly-21}" width="38" height="38" rx="8" fill="#FFE8B5" stroke="#D97706" stroke-width="4"/>')
    out.append(f'<text x="{lx+52}" y="{ly+5}" class="legend">relocated / replacement key</text>')
    lx+=395
    out.append(f'<rect x="{lx}" y="{ly-21}" width="38" height="38" rx="8" fill="url(#offPat)" stroke="#4B5568" stroke-width="2"/>')
    out.append(f'<text x="{lx+52}" y="{ly+5}" class="legend">disabled thumb</text>')
    # bottom fine print
    out.append(f'<text x="{x0}" y="{y+642}" class="fine">Center inner keys = encoder push: left Mute · right M3 (middle click).   Click: L / R / M.   BAT + LINK = LED indicators.   BT = Bluetooth profile.</text>')
    return ''.join(out)

COLOR_ACCENT='#4F46E5'

def build_svg():
    keys=rb.load_keys()
    out=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',DEFS,f'''<style>
      .main {{ font-family:"Helvetica Neue",Helvetica,Arial,sans-serif; font-weight:650; fill:#202632; text-anchor:middle; dominant-baseline:central; }}
      .badge {{ font-family:"Helvetica Neue",Helvetica,Arial,sans-serif; font-weight:700; fill:#FFFFFF; text-anchor:middle; dominant-baseline:central; font-size:0.143px; letter-spacing:0.004px; }}
      .off {{ font-family:"Helvetica Neue",Helvetica,Arial,sans-serif; font-weight:700; fill:#AEB8CA; text-anchor:middle; dominant-baseline:central; font-size:0.185px; letter-spacing:0.02px; }}
      .ptitle {{ font-family:"Helvetica Neue",Helvetica,Arial,sans-serif; font-size:34px; font-weight:750; letter-spacing:0.5px; }}
      .psub {{ font-family:"Helvetica Neue",Helvetica,Arial,sans-serif; font-size:24px; font-weight:450; fill:#5D6676; }}
      .chip {{ font-family:"Helvetica Neue",Helvetica,Arial,sans-serif; font-size:18px; font-weight:700; text-anchor:middle; dominant-baseline:central; letter-spacing:0.7px; }}
      .gtitle {{ font-family:"Helvetica Neue",Helvetica,Arial,sans-serif; font-size:39px; font-weight:800; fill:#111827; letter-spacing:0.8px; }}
      .gh {{ font-family:"Helvetica Neue",Helvetica,Arial,sans-serif; font-size:25px; font-weight:700; fill:#1F2430; }}
      .gh2 {{ font-family:"Helvetica Neue",Helvetica,Arial,sans-serif; font-size:23px; font-weight:750; fill:#1F2430; }}
      .chipkey {{ font-family:"Helvetica Neue",Helvetica,Arial,sans-serif; font-weight:700; fill:#FFFFFF; text-anchor:middle; dominant-baseline:central; }}
      .holdword {{ font-family:"Helvetica Neue",Helvetica,Arial,sans-serif; font-size:21px; font-weight:500; fill:#5D6676; text-anchor:middle; }}
      .pillwhite {{ font-family:"Helvetica Neue",Helvetica,Arial,sans-serif; font-size:17px; font-weight:750; fill:#FFFFFF; text-anchor:middle; dominant-baseline:central; letter-spacing:0.3px; }}
      .note {{ font-family:"Helvetica Neue",Helvetica,Arial,sans-serif; font-size:23px; font-weight:450; fill:#4B5563; }}
      .notelead {{ font-weight:700; fill:#1F2430; }}
      .rline {{ font-family:"Helvetica Neue",Helvetica,Arial,sans-serif; font-size:25px; fill:#1F2430; }}
      .rsub {{ font-family:"Helvetica Neue",Helvetica,Arial,sans-serif; font-size:23px; fill:#5D6676; }}
      .rbold {{ font-weight:700; fill:#1F2430; }}
      .rdim {{ font-size:20px; fill:#7B8494; }}
      .rsmall {{ font-family:"Helvetica Neue",Helvetica,Arial,sans-serif; font-size:18.5px; font-weight:450; fill:#5D6676; }}
      .legend {{ font-family:"Helvetica Neue",Helvetica,Arial,sans-serif; font-size:21px; font-weight:500; fill:#414A59; }}
      .legpill {{ font-family:"Helvetica Neue",Helvetica,Arial,sans-serif; font-size:16px; font-weight:750; fill:#FFFFFF; text-anchor:middle; dominant-baseline:central; }}
      .fine {{ font-family:"Helvetica Neue",Helvetica,Arial,sans-serif; font-size:18px; font-weight:450; fill:#7B8494; }}
    </style>''',f'<rect width="{W}" height="{H}" fill="{BG}"/>']
    # top header
    out.append(f'<text x="{OUTER}" y="80" class="gtitle" style="font-size:53px;letter-spacing:1px">CORNIX · ZMK 34-KEY MIRYOKU</text>')
    out.append(f'<text x="{OUTER}" y="126" class="psub" style="font-size:27px">Two-thumb layout on the Cornix (same 34-key core as Ferris Sweep) · visual cheat sheet</text>')
    # header legend chips right
    out.append(f'<rect x="{W-OUTER-316}" y="48" width="316" height="58" rx="29" fill="#1F2937"/>')
    out.append(f'<text x="{W-OUTER-158}" y="80" style="font-family:Helvetica,Arial,sans-serif;font-size:23px;font-weight:700;fill:#FFFFFF;text-anchor:middle">ZMK firmware · 34 keys</text>')
    # guide top right
    out.append(guide_card(OUTER+PANEL_W+GAP_X,ROWS_Y[0],PANEL_W,PANEL_H))
    for i,(layer,sub) in enumerate(PANELS):
        if i==0:
            x,y=OUTER,ROWS_Y[0]
        else:
            idx=i # 1..8 -> grid slots after guide? index 1 top? Wait BASE=0, guide slot1, NAV=2 => row1 col0.
            slot=i+1
            row=slot//2; col=slot%2
            x=OUTER+col*(PANEL_W+GAP_X); y=ROWS_Y[row]
        out.append(panel(layer,sub,x,y,PANEL_W,PANEL_H,keys))
    out.append('</svg>')
    return ''.join(out)

def rasterize(svg,out):
    out.parent.mkdir(parents=True,exist_ok=True)
    chrome=None
    for c in rb.CHROME_CANDIDATES:
        found=shutil.which(c) if not c.startswith('/') else (c if Path(c).exists() else None)
        if found: chrome=found; break
    if not chrome: raise SystemExit('no Chrome')
    with tempfile.TemporaryDirectory() as td:
        page=Path(td)/'page.html'
        page.write_text('<html><head><meta charset="utf-8"><style>html,body{margin:0;padding:0;background:'+BG+'}svg{display:block}</style></head><body>'+svg+'</body></html>')
        png=Path(td)/'out.png'
        cmd=[chrome,'--headless=new','--disable-gpu','--hide-scrollbars','--force-device-scale-factor=1',f'--window-size={W},{H}',f'--screenshot={png}',page.as_uri()]
        r=subprocess.run(cmd,capture_output=True,text=True)
        if r.returncode!=0 or not png.exists():
            print(r.stderr[-2000:]); raise SystemExit('Chrome failed')
        shutil.copyfile(png,out)

if __name__=='__main__':
    out=ROOT/'images/cornix-zmk-cheatsheet.png'
    svg=build_svg()
    rasterize(svg,out)
    print('wrote',out,out.stat().st_size)
