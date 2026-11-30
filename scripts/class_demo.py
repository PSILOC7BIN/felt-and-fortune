"""Put Felt & Fortune online from this laptop for the class demo, with a QR code on the last slide.

Run it right before presenting and leave it running until the demo is over:

    python scripts/class_demo.py

It does four things:
  1. Starts a separate copy of the site on port 8100 with its own database (data/class-demo.sqlite3),
     so classmates' accounts never mix with your real data.
  2. Opens a temporary public https link with Cloudflare's tunnel tool (a new link every run).
  3. Makes a QR code for that link and writes
       presentation/final/Felt_and_Fortune_Final_Presentation_LIVE.pptx
     (your deck with the QR code on the last slide), plus a full-screen QR page as a backup.
  4. Keeps the site and the link up until you press Ctrl+C.
"""
import html, json, os, re, shutil, subprocess, sys, tempfile, threading, time, urllib.request, webbrowser, zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FINAL = ROOT / 'presentation' / 'final'
DECK = FINAL / 'Felt_and_Fortune_Final_Presentation.pptx'
LIVE_DECK = FINAL / 'Felt_and_Fortune_Final_Presentation_LIVE.pptx'
QR_PAGE = FINAL / 'class-demo-qr.html'
PORT = 8100
CLOUDFLARED = next((p for p in [shutil.which('cloudflared'), r'C:\Program Files (x86)\cloudflared\cloudflared.exe',
                                r'C:\Program Files\cloudflared\cloudflared.exe'] if p and Path(p).exists()), None)


def say(msg): print(f'  {msg}', flush=True)


def wait_for(url, seconds):
    end = time.time() + seconds
    while time.time() < end:
        try:
            with urllib.request.urlopen(url, timeout=5) as r:
                if r.status < 500: return True
        except Exception:
            time.sleep(1.5)
    return False


def start_site():
    env = dict(os.environ, PORT=str(PORT), HOST='127.0.0.1', DATABASE_PATH=str(ROOT / 'data' / 'class-demo.sqlite3'),
               COOKIE_SECURE='1')
    proc = subprocess.Popen([sys.executable, str(ROOT / 'server.py')], cwd=ROOT, env=env,
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    if not wait_for(f'http://127.0.0.1:{PORT}/', 30): sys.exit('The site did not start on port 8100. Is something else using it?')
    return proc


def start_tunnel():
    if not CLOUDFLARED: sys.exit('cloudflared is not installed. Run: winget install --id Cloudflare.cloudflared')
    proc = subprocess.Popen([CLOUDFLARED, 'tunnel', '--no-autoupdate', '--url', f'http://127.0.0.1:{PORT}'],
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding='utf-8', errors='replace')
    found = {}
    def read():
        for line in proc.stdout:
            m = re.search(r'https://[a-z0-9-]+\.trycloudflare\.com', line)
            if m and 'url' not in found: found['url'] = m.group(0)
    threading.Thread(target=read, daemon=True).start()
    end = time.time() + 60
    while 'url' not in found and time.time() < end and proc.poll() is None: time.sleep(0.5)
    if 'url' not in found: proc.terminate(); sys.exit('Could not get a public link from Cloudflare. Check the internet connection and try again.')
    return proc, found['url']


def qr_svg(url, scale):
    import segno
    import io
    buf = io.BytesIO()
    segno.make(url, error='m').save(buf, kind='svg', scale=scale, border=2, dark='#1C1C1E', light='#FFFFFF', xmldecl=False, svgns=True,
                                    omitsize=True)  # viewBox only, so CSS can size it
    return buf.getvalue().decode('utf-8')


def add_qr_card(slide_png, url):
    """Draw a white card with the QR code and link in the empty lower-right area of the last slide."""
    import io, segno
    from PIL import Image, ImageDraw, ImageFont
    img = Image.open(io.BytesIO(slide_png)).convert('RGB')
    k = img.width / 1920
    def px(v): return round(v * k)
    draw = ImageDraw.Draw(img)
    x0, y0, x1, y1 = px(1300), px(430), px(1792), px(990)
    draw.rounded_rectangle((x0, y0 + px(10), x1, y1 + px(10)), radius=px(40), fill='#0050A8')
    draw.rounded_rectangle((x0, y0, x1, y1), radius=px(40), fill='#FFFFFF')
    def font(names, size):
        for n in names:
            try: return ImageFont.truetype(n, px(size))
            except OSError: pass
        return ImageFont.load_default()
    head = font(['segoeuib.ttf', 'arialbd.ttf'], 34)
    small = font(['arialbd.ttf', 'segoeuib.ttf'], 18)
    cx = (x0 + x1) // 2
    draw.text((cx, y0 + px(52)), 'Scan to try it on your phone', font=head, fill='#1C1C1E', anchor='mm')
    buf = io.BytesIO(); segno.make(url, error='m').save(buf, kind='png', scale=10, border=2, dark='#1C1C1E', light='#FFFFFF')
    qr = Image.open(io.BytesIO(buf.getvalue())).convert('RGB').resize((px(400), px(400)), Image.NEAREST)
    img.paste(qr, (cx - qr.width // 2, y0 + px(92)))
    draw.text((cx, y0 + px(520)), url.replace('https://', ''), font=small, fill='#4A4A50', anchor='mm')
    out = io.BytesIO(); img.save(out, 'PNG'); return out.getvalue()


def write_live_deck(url):
    """Copy the deck with the QR card added to the picture on its last slide."""
    with zipfile.ZipFile(DECK) as z:
        pres = z.read('ppt/presentation.xml').decode()
        rels = z.read('ppt/_rels/presentation.xml.rels').decode()
        last_rid = re.findall(r'<p:sldId [^>]*r:id="(rId\d+)"', pres)[-1]
        rel = re.search(rf'<Relationship [^>]*Id="{last_rid}"[^>]*>', rels).group(0)
        slide_path = 'ppt/' + re.search(r'Target="([^"]+)"', rel).group(1).lstrip('/').replace('ppt/', '')
        srels = z.read(slide_path.replace('slides/', 'slides/_rels/') + '.rels').decode()
        target = 'ppt/media/' + re.search(r'Target="\.\./media/([^"]+)"', srels).group(1)
        new_png = add_qr_card(z.read(target), url)
        with zipfile.ZipFile(LIVE_DECK, 'w', zipfile.ZIP_DEFLATED) as out:
            for item in z.infolist():
                out.writestr(item, new_png if item.filename == target else z.read(item.filename))
        return new_png


def write_qr_page(url):
    """Full-screen backup page in the deck's style: blue background, white card with the code."""
    short = html.escape(url.replace('https://', ''))
    QR_PAGE.write_text(f'''<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1"><title>Try Felt &amp; Fortune</title>
<link href="https://fonts.googleapis.com/css2?family=Nunito:wght@800;900&family=Inter:wght@400;600;700&display=swap" rel="stylesheet">
<style>
*{{box-sizing:border-box}}
html,body{{margin:0;height:100%}}
body{{background:#0A5FD1;color:#F7F7FA;font-family:Inter,Arial,sans-serif;display:flex;align-items:center;justify-content:center;
     padding:6vh 7vw;gap:6vw}}
.text{{flex:1 1 0;max-width:46vw}}
.eyebrow{{margin:0 0 2.2vh;font:800 clamp(14px,2.2vh,26px) Nunito,Arial,sans-serif;letter-spacing:.18em;text-transform:uppercase;color:#CFE3FF}}
h1{{margin:0;font:900 clamp(40px,10vh,128px)/1.02 Nunito,Arial,sans-serif;letter-spacing:-.02em}}
.lead{{margin:3.5vh 0 0;font-size:clamp(18px,3.1vh,36px);line-height:1.45;color:#E3EEFF;max-width:36ch}}
ol{{margin:3vh 0 0;padding-left:1.3em;font-size:clamp(16px,2.6vh,30px);line-height:1.6;color:#E3EEFF}}
.card{{flex:0 0 auto;background:#FFFFFF;border-radius:4.5vh;padding:4vh 4vh 3vh;box-shadow:0 1.2vh 0 #0050A8;
      display:flex;flex-direction:column;align-items:center;gap:2vh}}
.card .label{{margin:0;font:900 clamp(18px,3.6vh,42px) Nunito,Arial,sans-serif;color:#1C1C1E}}
.card svg{{display:block;width:min(56vh,40vw);height:min(56vh,40vw)}}
.card .url{{margin:0;font:700 clamp(12px,1.9vh,22px) Inter,Arial,sans-serif;color:#4A4A50;max-width:min(56vh,40vw);
      text-align:center;overflow-wrap:anywhere}}
@media (max-aspect-ratio:1/1){{body{{flex-direction:column;text-align:center}}.text{{max-width:none}}ol{{display:none}}
  .card svg{{width:70vw;height:70vw}}.card .url{{max-width:70vw}}}}
</style></head><body>
<div class="text">
  <p class="eyebrow">Live demo</p>
  <h1>Try it on your phone.</h1>
  <p class="lead">Point your camera at the code, then:</p>
  <ol><li>Tap <b>Get started</b></li><li>Take the placement survey</li><li>Play your first lesson</li></ol>
</div>
<div class="card">
  <p class="label">Scan me</p>
  {qr_svg(url, 10)}
  <p class="url">{short}</p>
</div>
</body></html>''', encoding='utf-8')


def main():
    print('\nFelt & Fortune class demo\n')
    say('Starting a separate copy of the site for the class (port 8100, its own database)...')
    site = start_site()
    say('Opening a public link through Cloudflare...')
    tunnel, url = start_tunnel()
    say(f'Public link: {url}')
    say('Waiting until the link works from the internet...')
    if not wait_for(url, 90): say('The link is slow to come up. It usually starts working within a minute.')
    say('Making the QR code and the presentation with the code on the last slide...')
    write_qr_page(url)
    try:
        write_live_deck(url)
        say(f'Presentation with QR code: {LIVE_DECK}')
    except Exception as e:
        say(f'Could not build the presentation copy ({e}); use the full-screen QR page instead.')
    say(f'Full-screen QR page (backup): {QR_PAGE}')
    try: webbrowser.open(QR_PAGE.as_uri())
    except Exception: pass
    print(f'\n  Ready. Present from {LIVE_DECK.name}. Keep this window open; press Ctrl+C when the demo is over.\n', flush=True)
    try:
        while site.poll() is None and tunnel.poll() is None: time.sleep(1)
        print('  The site or the link stopped unexpectedly. Run the script again for a new link.')
    except KeyboardInterrupt:
        print('\n  Stopping the link and the site...')
    finally:
        for p in (tunnel, site):
            if p.poll() is None: p.terminate()


if __name__ == '__main__':
    main()
