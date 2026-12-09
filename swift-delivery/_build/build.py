import re, sys
src, dst, css_path, js_path = sys.argv[1:5]
s = open(src).read()

def one(a, b, cnt=1):
    global s
    n = s.count(a)
    assert n == cnt, (n, a[:80])
    s = s.replace(a, b)

def rx(pat, rep, cnt=1, flags=re.S):
    global s
    s2, n = re.subn(pat, rep, s, flags=flags)
    assert n == cnt, (n, pat[:80])
    s = s2

# 1. centre: the export wrapper was a fixed 1440px canvas
rx(r'<div class="export-wrapper" style="\s*width: 1440px;\s*min-height: 812px;', '<div class="export-wrapper" style="\n    width: 100%;\n    min-height: 100svh;')

# 2. hero pill badge -> folded into the supporting line
rx(r'\n\s*<div\s+class="inline-flex items-center gap-2 border-2 border-ink rounded-full px-4 py-1\.5 text-sm font-bold bg-background">.*?</div>(?=\s*<h1)', '')
one('<span data-file="/screens/landing-swift.jsx" data-idx="4">Simple shipping, real-time tracking\n                            and reliable last-mile\n                            delivery. Book in seconds, watch every meter live.</span>',
    '<span data-file="/screens/landing-swift.jsx" data-idx="4">90-minute pickup in 40 cities, upfront prices and a live map of every meter. Book in seconds.</span>')
one('<h1 class="font-headings font-bold tracking-tight leading-[0.95] text-6xl mt-6">', '<h1 class="hero-title font-headings font-bold tracking-tight leading-[0.95] text-6xl mt-2" data-split>')

# 3. invented logo strip ("Trusted by teams at") -> removed
rx(r'\n\s*<div class="flex items-center justify-between mt-8 opacity-70" data-reveal>\s*<span class="text-xs font-bold tracking-wide text-muted-foreground">.*?TRUSTED BY TEAMS AT.*?</div>\s*</div>', '')

# 4. eyebrow labels above headings -> removed
rx(r'\n\s*<div class="text-sm font-bold text-primary flex items-center gap-2">\s*<span class="w-6 h-\[3px\] bg-primary rounded-full"></span><span\s*data-file="/screens/landing-swift.jsx" data-idx="18">WHAT WE MOVE</span>\s*</div>', '')
rx(r'\n\s*<div class="text-sm font-bold text-primary">\s*<span data-file="/screens/landing-swift.jsx" data-idx="33">HOW SWIFT WORKS</span>\s*</div>', '')
rx(r'\n\s*<div class="text-sm font-bold text-lime">\s*<span data-file="/screens/landing-swift.jsx" data-idx="48">COVERAGE</span>\s*</div>', '')
rx(r'\n\s*<div class="text-sm font-bold text-primary">\s*<span data-file="/screens/landing-swift.jsx" data-idx="59">PRICING</span>\s*</div>', '')
rx(r'\n\s*<div class="text-xs font-bold bg-black/20 inline-block px-3 py-1 rounded-full">\s*<span data-file="/screens/landing-swift.jsx" data-idx="81">SWIFT FOR BUSINESS</span>\s*</div>', '')
rx(r'\n\s*<span class="text-xs font-bold bg-primary text-white px-3 py-1 rounded-full"><span\s*data-file="/screens/landing-swift.jsx" data-idx="68">MOST POPULAR</span></span>', '')
one('<div class="font-headings font-bold text-xl mt-2">Swift Pro</div>', '<div class="font-headings font-bold text-xl">Swift Pro</div>')
one('data-idx="61">PACKAGE SIZE</span>', 'data-idx="61">Package size</span>')
# headings that sat under removed labels lose their top margin
one('<h2 class="font-headings font-bold text-4xl mt-3 tracking-tight">', '<h2 class="font-headings font-bold text-4xl tracking-tight">')
one('<h2 class="font-headings font-bold text-4xl tracking-tight mt-2 leading-tight">', '<h2 class="font-headings font-bold text-4xl tracking-tight leading-tight">')
one('<h2 class="font-headings font-bold text-4xl mt-2 leading-tight">', '<h2 class="font-headings font-bold text-4xl leading-tight">')
one('<h2 class="font-headings font-bold text-3xl mt-2">', '<h2 class="font-headings font-bold text-3xl">')
one('<h3 class="font-headings font-bold text-3xl mt-3 leading-tight">', '<h3 class="font-headings font-bold text-3xl leading-tight">')

# 5. step numbers 01/02/03 -> the step's own icon moves into the square
def step_fix(m):
    box, num, body = m.group(1), m.group(2), m.group(3)
    ic = re.search(r'<span class="text-primary" style="[^"]*" data-icon="[^"]+"[^>]*>.*?</svg></span>', body, re.S)
    assert ic, num
    icon = ic.group(0).replace('class="text-primary"', 'class="step-ic" aria-hidden="true"')
    body = body.replace(ic.group(0), '')
    return box + icon + '</div>' + body
rx(r'(<div\s+class="w-10 h-10 rounded-md bg-ink text-white font-headings font-bold flex items-center justify-center text-sm shrink-0">)\s*(0[123])\s*</div>(.*?</svg></span>)', step_fix, cnt=3)

# 6. hooks for the polish layer
one('class="bg-cream border-2 border-ink rounded-xl p-10 flex gap-10" data-reveal>', 'class="how bg-cream border-2 border-ink rounded-xl p-10 flex gap-10" data-reveal>')
one('<div class="w-[420px] shrink-0">', '<div class="how-side w-[420px] shrink-0">')
one('class="relative flex items-stretch justify-between px-8 pt-8 pb-0 min-h-[420px]">', 'class="scene-row relative flex items-stretch justify-between px-8 pt-8 pb-0 min-h-[420px]">')
one('<div class="flex flex-col justify-end w-[240px] shrink-0" data-layer="0.6">', '<div class="scene-hub flex flex-col justify-end w-[240px] shrink-0" data-layer="0.6">')
one('<div class="w-[270px] shrink-0 flex flex-col gap-3 pb-6" data-layer="0.75">', '<div class="scene-track w-[270px] shrink-0 flex flex-col gap-3 pb-6" data-layer="0.75">')
one('class="bg-primary border-2 border-ink rounded-xl px-10 py-10 flex items-center justify-between text-white overflow-hidden relative" data-reveal>', 'class="cta bg-primary border-2 border-ink rounded-xl px-10 py-10 flex items-center justify-between text-white overflow-hidden relative" data-reveal>')
one('<div class="flex justify-between gap-10">', '<div class="foot-row flex justify-between gap-10">')
one('<div class="bg-primary rounded-lg p-6 w-[300px]">', '<div class="foot-offer bg-primary rounded-lg p-6 w-[300px]">')
one('<div class="flex items-end justify-between" data-reveal>', '<div class="svc-head flex items-end justify-between" data-reveal>')
one('class="flex items-center bg-background border-2 border-ink rounded-md pl-4 pr-2 py-2 w-[380px] justify-between">', 'class="hero-input flex items-center bg-background border-2 border-ink rounded-md pl-4 pr-2 py-2 w-[380px] justify-between">')
one('<div class="grid grid-cols-4 gap-4 mt-8" data-reveal-group>', '<div class="svc-grid grid grid-cols-4 gap-4 mt-8" data-reveal-group>')
one('<div class="border-2 border-ink rounded-xl overflow-hidden grid grid-cols-3 bg-background" data-reveal-group>', '<div class="price-grid border-2 border-ink rounded-xl overflow-hidden grid grid-cols-3 bg-background" data-reveal-group>')
one('<div class="p-10 col-span-1 bg-cream border-r-2 border-ink">', '<div class="price-calc p-10 col-span-1 bg-cream border-r-2 border-ink">')
# route svg: give the dashed path an id and a courier that drives it (signature move)
one('<path d="M 80 340 C 220 300, 280 180, 440 190 S 700 120, 920 160" stroke="#1A120B"', '<path id="hero-route" d="M 80 340 C 220 300, 280 180, 440 190 S 700 120, 920 160" stroke="#1A120B"')

one('<div class="flex items-center justify-center gap-3 mt-7">', '<div class="hero-cta flex items-center justify-center gap-3 mt-7">')
one('<div class="flex items-center justify-center gap-6 mt-5 text-sm font-medium text-ink-soft">', '<div class="hero-trust flex items-center justify-center gap-6 mt-5 text-sm font-medium text-ink-soft">')

one('data-idx="82">Warehouses, vans and drivers,\n                                without owning any.</span>', 'data-idx="82">Vans and drivers, without owning any.</span>')
rx(r'<h3 class="font-headings font-bold text-3xl mt-4 leading-tight">(\s*<span data-file="/screens/landing-swift.jsx" data-idx="72">.*?</span>\s*)</h3>', r'<blockquote class="quote-lead font-headings font-bold text-3xl mt-4 leading-tight">\1</blockquote>')

# lighter, honest details
rx(r'href="https://fonts.googleapis.com/css2\?family=DM\+Sans[^"]*"', 'href="https://fonts.googleapis.com/css2?family=Geist:wght@400;500;600;700&family=Space+Grotesk:wght@500;600;700&display=swap"')
one('--font-body: Inter;', '--font-body: Geist;')
s = s.replace(' border-t border-ink/15', '')
s = s.replace('bg-cream border border-border rounded-lg p-5', 'bg-cream rounded-lg p-5')
s = s.replace('bg-background border border-border rounded-lg p-4', 'bg-background rounded-lg p-4')
s = s.replace(' border border-white/10 px-3 py-1.5 rounded-full', ' px-3 py-1.5 rounded-full')
one('gap-x-6 gap-y-1 border-t border-white/10', 'gap-x-6 gap-y-1')
one('data-idx="30">Effortless returns</span>', 'data-idx="30">Doorstep returns</span>')
rx(r'<div class="absolute inset-0 opacity-60" style="\s*background-image: radial-gradient\([^)]*\);\s*background-size: 22px 22px;\s*"></div>', '')

one('data-scene3d data-component="@components/HeroWorld.jsx">', 'data-scene3d data-ui data-component="@components/HeroWorld.jsx">')
one('<div class="how-side w-[420px] shrink-0">', '<div class="how-side w-[420px] shrink-0" data-ui>')
one('<div class="price-calc p-10', '<div data-ui class="price-calc p-10')

# 7. images: never let a broken image wreck the layout
s = re.sub(r'<img (?![^>]*onerror)', '<img loading="lazy" decoding="async" onerror="this.style.visibility=\'hidden\'" ', s)
s = s.replace('loading="lazy" decoding="async" onerror="this.style.visibility=\'hidden\'" alt="3D warehouse', 'decoding="async" onerror="this.style.visibility=\'hidden\'" alt="3D warehouse')

# 8. title + meta
one('<title>Swift | Delivery at the speed of now</title>', '<title>Swift | Delivery at the speed of now</title>\n<meta name="description" content="90-minute pickup in 40 cities, upfront prices and a live map of every meter." />\n<meta name="theme-color" content="#1a120b" />')

# 9. polish CSS + JS appended
css = open(css_path).read(); js = open(js_path).read()
one('    </body>', '<style id="polish">\n' + css + '\n</style>\n<script>\n' + js + '\n</script>\n    </body>')
open(dst, 'w').write(s)
print('ok', len(s))
