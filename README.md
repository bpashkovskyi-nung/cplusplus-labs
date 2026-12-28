# Програмування. Лабораторний практикум з C++17

[Посібник у PDF](output/practicum.pdf) · [Редагований DOCX](output/practicum.docx) · [Правила роботи](MANUAL.md)

## Матеріали

- [Лабораторні роботи](labs/) та [додатки А і Б](appendices/) у форматі Quarto.
- [Технічні джерела](technical_sources.qmd) і [шаблон звіту для додатка В](assets/example_report.docx).
- [Завдання](docs/tasks/), [планування](docs/planning/), [вимоги до рев’ю](docs/reviews/) та [звіти перевірок](docs/reports/).

## Збірка й перевірка

Для роботи потрібні Python і пакети `python-docx`, `lxml`, `pypdf` та `Pillow`.

```powershell
python tools/build_v2_manual.py
python tools/static_cpp_audit.py
python tools/qa_csharp_style_final.py
```

Збирач записує DOCX у `output/practicum.docx`. Для контрольної збірки задайте інший шлях через `DOCX_OUT`. PDF експортують окремо. Для перевірки сторінок збережіть PNG із назвами `page-1.png`, `page-2.png` тощо в `render_csharp_style_latest/` або в каталозі, заданому через `QA_RENDER`.
