import re

with open('js/i18n.js', 'r', encoding='utf-8') as f:
    text = f.read()

# Delete crit 4
text = re.sub(r'\s*"crit-lbl-4"[^}]+},\s*"crit-p-4"[^}]+},', '', text)

# Rename 5 to 4
text = text.replace('"crit-lbl-5"', '"crit-lbl-4"').replace('"crit-p-5"', '"crit-p-4"')
# Rename 6 to 5
text = text.replace('"crit-lbl-6"', '"crit-lbl-5"').replace('"crit-p-6"', '"crit-p-5"')

with open('js/i18n.js', 'w', encoding='utf-8') as f:
    f.write(text)

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# delete item 04
# We will use regex to find <div class="criteria-number">04</div> up to the end of the enclosing <div class="criteria-item">
# Actually it's easier to find the exact block:
import re
# We need to remove the block that has criteria-number 04, and then change 05 to 04, and 06 to 05.
html_pattern = r'\s*<div class="criteria-item">\s*<div class="criteria-number">04</div>\s*<div class="criteria-text">\s*<div class="criteria-label" data-i18n="crit-lbl-4"></div>\s*<p data-i18n="crit-p-4"></p>\s*</div>\s*</div>'
html = re.sub(html_pattern, '', html)

# Then replace the labels for the remaining ones
html = html.replace('<div class="criteria-number">05</div>', '<div class="criteria-number">04</div>')
html = html.replace('data-i18n="crit-lbl-5"', 'data-i18n="crit-lbl-4"')
html = html.replace('data-i18n="crit-p-5"', 'data-i18n="crit-p-4"')

html = html.replace('<div class="criteria-number">06</div>', '<div class="criteria-number">05</div>')
html = html.replace('data-i18n="crit-lbl-6"', 'data-i18n="crit-lbl-5"')
html = html.replace('data-i18n="crit-p-6"', 'data-i18n="crit-p-5"')

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)
print("Criteria 04 deleted and renumbered!")
