from pathlib import Path

root = Path('manual_book')
files = [root/'index.qmd', root/'01_how_to_use.qmd']
files += sorted((root/'labs').glob('*.qmd'))
files += sorted((root/'appendices').glob('*.qmd'))
parts = []
for path in files:
    lines = path.read_text(encoding='utf-8').splitlines()
    while lines and (lines[0].strip() == '---' or ':' in lines[0] or lines[0].strip() == ''):
        if lines[0].strip() == '---':
            lines = lines[1:]
            while lines and lines[0].strip() != '---':
                lines = lines[1:]
            if lines: lines = lines[1:]
            break
        lines = lines[1:]
    parts.append(f'\n\n<!-- {path.name} -->\n\n' + '\n'.join(lines))
(root/'flat_book.qmd').write_text('---\ntitle: "Програмування мовою C++"\nsubtitle: "Лабораторний практикум"\nlang: uk\nformat:\n  html:\n    toc: true\n    number-sections: true\n---\n' + '\n'.join(parts), encoding='utf-8')
