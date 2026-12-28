from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

OUT = 'student_guide_and_course_audit.docx'
doc = Document()
sec = doc.sections[0]
sec.top_margin = Inches(1); sec.bottom_margin = Inches(1)
sec.left_margin = Inches(1); sec.right_margin = Inches(1)
styles = doc.styles
styles['Normal'].font.name = 'Calibri'; styles['Normal'].font.size = Pt(11)
styles['Normal'].paragraph_format.space_after = Pt(6)
for name, size, color in [('Heading 1',16,'2E74B5'),('Heading 2',13,'2E74B5'),('Heading 3',12,'1F4D78')]:
    s=styles[name]; s.font.name='Calibri'; s.font.size=Pt(size); s.font.bold=True; s.font.color.rgb=RGBColor.from_string(color)
    s.paragraph_format.space_before=Pt(14); s.paragraph_format.space_after=Pt(7)

def shade(cell, fill):
    tcPr=cell._tc.get_or_add_tcPr(); shd=OxmlElement('w:shd'); shd.set(qn('w:fill'), fill); tcPr.append(shd)
def table(headers, rows):
    t=doc.add_table(rows=1, cols=len(headers)); t.alignment=WD_TABLE_ALIGNMENT.CENTER; t.style='Table Grid'
    for i,h in enumerate(headers):
        c=t.rows[0].cells[i]; c.text=h; shade(c,'E8EEF5'); c.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
        for r in c.paragraphs[0].runs: r.bold=True
    for row in rows:
        cells=t.add_row().cells
        for i,val in enumerate(row): cells[i].text=str(val); cells[i].vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.TOP
    return t
def bullets(items):
    for x in items: doc.add_paragraph(x, style='List Bullet')
def numbered(items):
    for x in items: doc.add_paragraph(x, style='List Number')

p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER
r=p.add_run('ПРАКТИКУМ З C++'); r.bold=True; r.font.size=Pt(20); r.font.color.rgb=RGBColor.from_string('2E74B5')
p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER
r=p.add_run('Інструкція для студента та фінальний аудит курсу'); r.bold=True; r.font.size=Pt(14)
doc.add_paragraph('Документ призначений для підготовки, оформлення та захисту лабораторних робіт. Студент працює з файлами програм і звітами у форматі DOCX або PDF; службові засоби підготовки матеріалів курсу знати не потрібно.')

doc.add_heading('1. Як виконувати лабораторну роботу', level=1)
numbered([
'Прочитайте мету, перелік понять, обмеження та свій варіант завдання.',
'Напишіть програму у файлі .cpp. Дотримуйтеся теми поточної лабораторної й не використовуйте складніші засоби без дозволу викладача.',
'Переконайтеся, що програма відповідає умові та обмеженням поточної лабораторної.',
'Оформіть звіт у форматі DOCX або PDF, додайте код як текст і висновок.',
'Передайте файли за правилами курсу та підготуйтеся пояснити кожен суттєвий фрагмент програми.'
])
doc.add_heading('2. Формат звіту', level=1)
doc.add_paragraph('Рекомендована структура кожного звіту:')
numbered(['Титульна частина: назва закладу/дисципліни, номер і тема роботи, ПІБ, група, варіант, дата.','Мета роботи.','Умова свого варіанта.','Лістинг програми як звичайний текст із моноширинним шрифтом; скриншот не замінює код.','Короткий висновок: що реалізовано, які засоби C++ застосовано, які труднощі виникли.'])
doc.add_heading('3. Іменування файлів і подання', level=1)
doc.add_paragraph('Використовуйте латинські літери, цифри та підкреслення, без пробілів і кирилиці. Шаблон:')
doc.add_paragraph('Lab01_Surname_Name_Group_Variant.cpp\nLab01_Surname_Name_Group_Variant.docx або Lab01_Surname_Name_Group_Variant.pdf', style='Intense Quote')
bullets(['Номер лабораторної записуйте двома цифрами: Lab01, Lab02 тощо.','У назві звіту й програми мають збігатися ПІБ, група та номер варіанта.','Не надсилайте архів без узгодження; якщо архів дозволено, покладіть у нього лише потрібні файли.','Збережіть робочу копію до подання та відкрийте фінальні файли повторно, щоб перевірити їх читабельність.'])
doc.add_heading('4. Захист лабораторної', level=1)
doc.add_paragraph('Під час захисту студент має самостійно пояснити постановку задачі, алгоритм, типи даних і ключові оператори. Викладач може попросити:')
bullets(['передбачити результат для нового набору даних;','змінити умову, формулу або межі циклу;','пояснити призначення змінної, функції, масиву, рядка, вказівника чи файлового потоку — відповідно до теми;','знайти й виправити невелику помилку;','пояснити, чому обрані конструкції відповідають умові.'])
doc.add_heading('5. Загальні критерії оцінювання', level=1)
table(['Критерій','Бали','Що оцінюється'], [('Код і відповідність умові','50','Компілюється, розв’язує свій варіант, дотримується обмежень теми.'),('Пояснення і звіт','20','Зрозумілий опис, читабельний код, висновок і належне оформлення.'),('Захист','20','Самостійне пояснення та виконання коротких змін/уточнень.'),('Організація подання','10','Правильні файли, назви, формат і своєчасність.')])
doc.add_heading('6. Рекомендовані штрафи', level=1)
bullets(['Програма не компілюється або не запускається: до 50 балів за код залежно від причини.','Не виконано суттєву частину умови: мінус 5–20 балів за код.','Код подано лише скриншотом, без тексту: мінус 5 балів за звіт або доопрацювання на вимогу викладача.','Студент не може пояснити ключову частину рішення: зниження за захист; робота може бути повернена на повторний захист.','Використання конструкцій наступних тем без дозволу: мінус 5–10 балів або доопрацювання.','Плагіат чи подання чужого/згенерованого коду без розуміння: оцінюється за правилами закладу; захист є обов’язковим.'])
doc.add_heading('7. Фінальна інтеграційна перевірка курсу', level=1)
doc.add_paragraph('Перевірено комплект із 10 лабораторних робіт і додатків. Результати:')
table(['Перевірка','Результат','Висновок'], [('Майбутні теми','Пройдено','Лабораторії вводять поняття послідовно; складніші засоби не потрібні раніше відповідної теми.'),('Нумерація','Потребує виправлення','У поточному комплекті lab_04 і lab_05 залишаються окремими. Потрібно об’єднати цикли та функції в одну роботу й перенумерувати наступні лабораторії.'),('Варіанти','Пройдено','У кожній із 10 поточних лабораторій наявні 20 варіантів; після об’єднання треба повторно перевірити рівність варіантів.'),('Суперечності','Потребує повторної перевірки','Після фактичного об’єднання lab_04 і lab_05 потрібно перевірити всі внутрішні посилання та назви файлів.'),('Технічна збірка','Пройдено частково','Усі авторські матеріали успішно зібрані у службовий HTML-перегляд; компілятор C++ у середовищі перевірки не встановлений, тому запуск програм потребує локального компілятора.')])
doc.add_heading('8. Що студент отримує', level=1)
doc.add_paragraph('Студенту достатньо мати умову лабораторної, свій `.cpp`-файл і звіт у форматі DOCX або PDF. Додаткові службові файли підготовки курсу не є частиною студентської інструкції. Перед поданням перевірте три речі: програма запускається, файли відкриваються, код можете пояснити.')
footer=sec.footer.paragraphs[0]; footer.alignment=WD_ALIGN_PARAGRAPH.CENTER; footer.add_run('Практикум з C++ • інструкція студента та аудит курсу')
doc.save(OUT)
