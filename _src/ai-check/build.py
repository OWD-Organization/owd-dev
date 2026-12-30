"""Builds /ai-visibility-check/ from the site shell. Run from the repo root."""
import re
shell = open('who-we-serve/roofing/index.html', encoding='utf-8').read()
main = open('_src/ai-check/main.html', encoding='utf-8').read()
page = re.sub(r'<title>.*?</title>', "<title>AI Visibility Check (prototype) | Outwork'em Digital</title>\n<meta name=\"robots\" content=\"noindex, nofollow\">", shell, count=1)
page = re.sub(r'<meta (name="description"|name="twitter:[^"]*"|property="og:[^"]*")[^>]*>\n?', '', page)
page = re.sub(r'<link rel="canonical"[^>]*>\n?', '', page)
page = re.sub(r'<script type="application/ld\+json">.*?</script>\n?', '', page, flags=re.S)
page = re.sub(r'<style>\s*\.tp-hero.*?</style>', '<link rel="stylesheet" href="/css/ai-check.css">', page, count=1, flags=re.S)
page = re.sub(r'<main id="main">.*?</main>', lambda m: '<main id="main">\n' + main + '</main>', page, count=1, flags=re.S)
page = page.replace('</body>', '<script defer src="/js/ai-check.js"></script>\n</body>')
open('ai-visibility-check/index.html', 'w', encoding='utf-8').write(page)
print('wrote ai-visibility-check/index.html')
