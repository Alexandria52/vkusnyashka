# Модуль export_module.py (версия v2 - без лишних библиотек)
# Назначение: экспорт списка покупок в файл для Excel (.csv) и в файл для печати в PDF (.html).
# Работает на стандартных библиотеках Python (csv, os, webbrowser) - ничего дополнительно устанавливать не нужно.
# Авторы: Пушкова Александра Артемовна, Панова Дарья Дмитриевна
# Группа: ИСП-225т, АПОУ ВО "Вологодский Колледж Связи и Информационных Технологий"

import csv
import os
import webbrowser


def export_to_excel(a, b, c):
    # Параметр a: словарь списка покупок (продукт -> количество блюд)
    # Параметр b: список названий выбранных блюд
    # Параметр c: имя выходного файла (.csv - открывается прямо в Excel)
    if len(a) == 0:
        return False, "Список покупок пуст."

    try:
        # Кодировка utf-8-sig и разделитель ";" чтобы русский текст правильно открывался в Excel
        with open(c, "w", newline="", encoding="utf-8-sig") as d:
            e = csv.writer(d, delimiter=";")
            e.writerow(["Список покупок (программа Вкусняшка)"])
            e.writerow(["Выбранные блюда:", ", ".join(b)])
            e.writerow([])
            e.writerow(["Номер", "Продукт", "Количество вхождений (блюд)"])

            f = 1
            for g in a:
                e.writerow([f, g, a[g]])
                f = f + 1

        return True, "Файл для Excel сохранен: " + os.path.abspath(c)
    except Exception as h:
        return False, "Ошибка сохранения файла: " + str(h)


def export_to_pdf(a, b, c):
    # Параметр a: словарь списка покупок
    # Параметр b: список названий выбранных блюд
    # Параметр c: имя выходного файла (.html - открывается в браузере для сохранения в PDF)
    if len(a) == 0:
        return False, "Список покупок пуст."

    try:
        # Переменная d: формирование простой HTML-страницы для печати в PDF
        d = "<html><head><meta charset='utf-8'><title>Список покупок</title></head>"
        d = d + "<body style='font-family: Times New Roman; font-size: 14pt;'>"
        d = d + "<h2>Список покупок - Вкусняшка</h2>"
        d = d + "<p><b>Выбранные блюда:</b> " + ", ".join(b) + "</p>"
        d = d + "<ol>"
        for e in a:
            d = d + "<li>" + e + " (в блюдах: " + str(a[e]) + ")</li>"
        d = d + "</ol>"
        d = d + "<p style='color: gray; font-size: 11pt;'>Нажмите Ctrl+P в браузере и выберите 'Сохранить как PDF'.</p>"
        d = d + "</body></html>"

        with open(c, "w", encoding="utf-8") as f:
            f.write(d)

        # Автоматически открываем файл в браузере для удобного сохранения в PDF
        webbrowser.open("file://" + os.path.abspath(c))
        return True, "Файл открыт в браузере. Нажмите Ctrl+P и выберите 'Сохранить как PDF'."
    except Exception as g:
        return False, "Ошибка создания файла: " + str(g)
