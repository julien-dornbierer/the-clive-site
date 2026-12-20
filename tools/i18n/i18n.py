# Shared helpers: find the translatable pieces of an English page.
import re

SKIP_BLOCKS = re.compile(r'(<script\b.*?</script>|<style\b.*?</style>|<code\b.*?</code>|<!--.*?-->)', re.S | re.I)
ATTR = re.compile(r'\b(alt|placeholder|aria-label|title)="([^"]*)"')
META = re.compile(r'(<meta (?:name="description"|property="og:(?:title|description)") content=")([^"]*)(")')
TITLE = re.compile(r'(<title>)([^<]*)(</title>)')
LETTERS = re.compile(r'[A-Za-zÀ-ÿ]')


def translatable(s):
    s = s.strip()
    return bool(s) and bool(LETTERS.search(s))


def pieces(html):
    """Yield every translatable string of a page (text nodes, some attributes, title, meta)."""
    out = []
    for m in TITLE.finditer(html):
        out.append(m.group(2).strip())
    for m in META.finditer(html):
        out.append(m.group(2).strip())
    body = SKIP_BLOCKS.sub('', html)
    body = re.sub(r'<head>.*?</head>', '', body, flags=re.S)
    for m in ATTR.finditer(body):
        if translatable(m.group(2)):
            out.append(m.group(2).strip())
    for t in re.findall(r'>([^<]+)<', body):
        if translatable(t):
            out.append(' '.join(t.split()))
    return [p for p in out if translatable(p)]
