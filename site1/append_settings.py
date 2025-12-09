
with open('jazzmin_settings.py', 'r', encoding='utf-8') as f:
    content = f.read()

with open('site1/settings.py', 'a', encoding='utf-8') as f:
    f.write('\n' + content)
