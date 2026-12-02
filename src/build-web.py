# Builds the standalone PWA (ritmo-web/index.html) from the shared source index.html
import re, pathlib
src = pathlib.Path('src/ritmo-source.html').read_text(encoding='utf8')
i = src.index('<style>')
head_bits = src[:i]
head_bits = head_bits.replace('<title>Ritmo</title>\n', '').replace('<meta name="claude:viewport-fit-sides" content="cover">\n', '')
head_bits = head_bits.replace('<meta name="apple-mobile-web-app-capable" content="yes">\n', '').replace('<meta name="apple-mobile-web-app-title" content="Ritmo">\n', '')
body = src[i:]
style_end = body.index('</style>') + len('</style>')
style, rest = body[:style_end], body[style_end:]
style = style.replace('<style>', '<style>\nhtml{-webkit-text-size-adjust:100%}\nbody{margin:0;min-height:100vh;padding:env(safe-area-inset-top) env(safe-area-inset-right) env(safe-area-inset-bottom) env(safe-area-inset-left)}', 1)
fb = '''<script src="firebase-config.js"></script>
<script>if (window.RITMO_FIREBASE) { for (const m of ["app", "auth", "firestore"]) document.write('<script src="https://www.gstatic.com/firebasejs/10.14.1/firebase-' + m + '-compat.js"><\\/script>'); }</script>
'''
rest = rest.replace('<script>', fb + '<script>', 1)
out = f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Ritmo</title>
<meta name="description" content="Tus metas y entrenos, día a día.">
<meta name="theme-color" content="#FFFFFF" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0B0B0C" media="(prefers-color-scheme: dark)">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<meta name="apple-mobile-web-app-title" content="Ritmo">
<link rel="manifest" href="manifest.webmanifest">
<link rel="apple-touch-icon" href="icons/apple-touch-icon.png">
<link rel="icon" type="image/png" sizes="192x192" href="icons/icon-192.png">
{head_bits}{style}
</head>
<body>
{rest.strip()}
</body>
</html>
'''
pathlib.Path('index.html').write_text(out, encoding='utf8')
print('built', len(out))
