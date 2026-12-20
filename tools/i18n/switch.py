# One language switch for every page of the site: in the header, after the main menu.
# apply(html, items, current, label) removes any older switch (footer block, in-page
# <nav class="lang label">) and inserts the header switch. items = [(code, href), ...].
import re

SHORT = {"en": "EN", "fr": "FR", "de": "DE"}
FULL = {"en": "English", "fr": "Français", "de": "Deutsch"}
LABEL = {"en": "Language", "fr": "Langue", "de": "Sprache"}
REMEMBER = ("<script>document.querySelectorAll('[data-lang]').forEach(function(a){a.addEventListener('click',function(){"
            "try{localStorage.setItem('tc-lang',a.getAttribute('data-lang'))}catch(e){}})});</script>")
OLD_FOOTER = re.compile(r'<!--i18n:switch-->.*?<!--/i18n:switch-->\n\s*', re.S)
OLD_INPAGE = re.compile(r'[ \t]*<nav class="lang label"[^>]*>.*?</nav>\n([ \t]*<script>document\.querySelectorAll\(\'\[data-lang\]\'\).*?</script>\n?)?', re.S)


def block(items, current, label=None):
    links = []
    for code, href in items:
        cur = ' aria-current="page"' if code == current else ''
        links.append(f'<a href="{href}" hreflang="{code}" lang="{code}" data-lang="{code}" title="{FULL[code]}"{cur}>{SHORT[code]}</a>')
    return (f'<!--i18n:switch-->\n  <nav class="lsw label" aria-label="{label or LABEL.get(current, "Language")}">\n    '
            + '\n    '.join(links) + '\n  </nav>\n  ' + REMEMBER + '\n  <!--/i18n:switch-->\n')


def apply(html, items, current, label=None):
    html = OLD_FOOTER.sub('', html)
    html = OLD_INPAGE.sub('', html)
    assert html.count('</header>') == 1
    return html.replace('</header>', block(items, current, label) + '</header>')
