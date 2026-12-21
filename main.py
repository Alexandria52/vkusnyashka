# Главный файл main.py (версия v5 - отдельная вкладка добавления новых рецептов)
# Программа: Вкусняшка (учет рецептов, подбор блюд и составление списка продуктов, экспорт)
# Авторы проекта: Пушкова Александра Артемовна и Панова Дарья Дмитриевна
# Группа: ИСП-225т
# Учебное заведение: АПОУ ВО "Вологодский Колледж Связи и Информационных Технологий"

import customtkinter as ctk
from tkinter import messagebox, filedialog
import data_module
import export_module

# Настройка внешнего вида CustomTkinter (по аналогии с примером)
ctk.set_appearance_mode("Light")
ctk.set_default_color_theme("green")

# Переменные цветов по макету дизайна
a = "#8A7476"   # основной фон окна (пыльно-коричневый)
b = "#544545"   # боковая панель меню (темно-коричневый)
c = "#C4E19A"   # цвет кнопок и нижних карточек (светло-зеленый)
d = "#F3F1D6"   # цвет верхних панелей и основного блока (кремовый)
e = "#3A3030"   # цвет основного текста

# Переменная f: главное окно приложения с автоматическим подгоном под размер
f = ctk.CTk()
f.geometry("1040x680")
f.minsize(820, 560)
f.resizable(True, True)
f.title("Вкусняшка - Книга рецептов и список продуктов")
f.configure(fg_color=a)

# Переменная g: список выбранных блюд для списка покупок
g = []

# Настройка адаптивной сетки главного окна
f.grid_columnconfigure(0, weight=0, minsize=195)
f.grid_columnconfigure(1, weight=1)
f.grid_rowconfigure(1, weight=1)

# --- БЛОК 1: Боковая панель навигации слева ---
h = ctk.CTkFrame(f, width=195, fg_color=b, corner_radius=16)
h.grid(row=0, column=0, rowspan=3, padx=12, pady=12, sticky="ns")
h.grid_propagate(False)

# --- БЛОК 2: Верхняя панель приветствия ---
i = ctk.CTkFrame(f, height=56, fg_color=d, corner_radius=18)
i.grid(row=0, column=1, padx=(0, 12), pady=(12, 8), sticky="ew")

# Метка приветствия
j = ctk.CTkLabel(
    i,
    text="Добро пожаловать, пользователь!",
    font=("Times New Roman", 18, "bold"),
    text_color=e
)
j.pack(side="left", padx=20, pady=12)

# Метка версии справа без сокращений
k = ctk.CTkLabel(
    i,
    text="Программа Вкусняшка, версия 1.1",
    font=("Times New Roman", 14),
    text_color=e
)
k.pack(side="right", padx=20, pady=12)

# --- БЛОК 3: Главная область содержимого (кремовая карточка) ---
l = ctk.CTkFrame(f, fg_color=d, corner_radius=20)
l.grid(row=1, column=1, padx=(0, 12), pady=8, sticky="nsew")
l.grid_columnconfigure(0, weight=1)
l.grid_rowconfigure(2, weight=1)

# --- БЛОК 4: Две нижние зеленые карточки-счетчики ---
m = ctk.CTkFrame(f, fg_color="transparent")
m.grid(row=2, column=1, padx=(0, 12), pady=(4, 12), sticky="ew")
m.grid_columnconfigure(0, weight=1)
m.grid_columnconfigure(1, weight=1)

n = ctk.CTkFrame(m, height=82, fg_color=c, corner_radius=18)
n.grid(row=0, column=0, padx=(0, 6), sticky="ew")
o = ctk.CTkLabel(
    n,
    text="Всего рецептов в базе: " + str(len(data_module.a)),
    font=("Times New Roman", 15, "bold"),
    text_color=e
)
o.pack(padx=16, pady=24)

p = ctk.CTkFrame(m, height=82, fg_color=c, corner_radius=18)
p.grid(row=0, column=1, padx=(6, 0), sticky="ew")
q = ctk.CTkLabel(
    p,
    text="Выбрано блюд для списка: 0",
    font=("Times New Roman", 15, "bold"),
    text_color=e
)
q.pack(padx=16, pady=24)


def update_counters():
    # Обновление счетчиков в нижних зеленых карточках
    o.configure(text="Всего рецептов в базе: " + str(len(data_module.a)))
    q.configure(text="Выбрано блюд для списка: " + str(len(g)))


def clear_main_area():
    # Очистка центральной области перед показом нового раздела
    for r in l.winfo_children():
        r.destroy()


def attach_card_hover(card_widget, inner_widgets):
    # Анимация подсветки карточки рецепта при наведении курсора
    normal_bg = "#FFFFFF"
    hover_bg = "#E8F4D4"
    normal_border = "#D8D2C2"
    hover_border = "#7FA84B"

    def on_enter(event):
        card_widget.configure(fg_color=hover_bg, border_color=hover_border)
        for iw in inner_widgets:
            try:
                iw.configure(fg_color=hover_bg)
            except Exception:
                pass

    def on_leave(event):
        x_pos = card_widget.winfo_pointerx() - card_widget.winfo_rootx()
        y_pos = card_widget.winfo_pointery() - card_widget.winfo_rooty()
        if 0 <= x_pos <= card_widget.winfo_width() and 0 <= y_pos <= card_widget.winfo_height():
            return
        card_widget.configure(fg_color=normal_bg, border_color=normal_border)
        for iw in inner_widgets:
            try:
                iw.configure(fg_color=normal_bg)
            except Exception:
                pass

    card_widget.bind("<Enter>", on_enter)
    card_widget.bind("<Leave>", on_leave)
    for iw in inner_widgets:
        iw.bind("<Enter>", on_enter)
        iw.bind("<Leave>", on_leave)


def show_recipes_view():
    # Вкладка 1: Просмотр, поиск и фильтрация рецептов в виде отдельных карточек
    clear_main_area()

    r = ctk.CTkLabel(
        l,
        text="Рецепты и фильтрация по продуктам",
        font=("Times New Roman", 18, "bold"),
        text_color=e
    )
    r.grid(row=0, column=0, sticky="w", padx=20, pady=(16, 8))

    s = ctk.CTkFrame(l, fg_color="transparent")
    s.grid(row=1, column=0, sticky="ew", padx=20, pady=4)
    s.grid_columnconfigure(0, weight=1)
    s.grid_columnconfigure(1, weight=1)

    t = ctk.CTkEntry(
        s,
        placeholder_text="Продукт (например: сыр)",
        font=("Times New Roman", 14),
        fg_color="#FFFFFF",
        text_color=e
    )
    t.grid(row=0, column=0, sticky="ew", padx=(0, 8), pady=4)

    u = ctk.CTkEntry(
        s,
        placeholder_text="Название блюда",
        font=("Times New Roman", 14),
        fg_color="#FFFFFF",
        text_color=e
    )
    u.grid(row=0, column=1, sticky="ew", padx=(0, 8), pady=4)

    v = ctk.CTkFrame(s, fg_color="transparent")
    v.grid(row=0, column=2, sticky="e", pady=4)

    w = ctk.CTkScrollableFrame(
        l,
        fg_color="transparent",
        corner_radius=12
    )
    w.grid(row=2, column=0, sticky="nsew", padx=20, pady=(8, 16))
    w.grid_columnconfigure(0, weight=1)

    def fill_list(x):
        for y in w.winfo_children():
            y.destroy()

        if len(x) == 0:
            z = ctk.CTkFrame(w, fg_color="#FFFFFF", corner_radius=14, border_width=1, border_color="#D8D2C2")
            z.grid(row=0, column=0, sticky="ew", pady=6, padx=4)
            aa = ctk.CTkLabel(
                z,
                text="По вашему запросу рецепты не найдены.",
                font=("Times New Roman", 14),
                text_color=e,
                fg_color="#FFFFFF"
            )
            aa.pack(anchor="w", padx=16, pady=14)
            attach_card_hover(z, [aa])
            return

        ab = 0
        for ac in x:
            ad = ctk.CTkFrame(
                w,
                fg_color="#FFFFFF",
                corner_radius=14,
                border_width=1,
                border_color="#D8D2C2"
            )
            ad.grid(row=ab, column=0, sticky="ew", pady=6, padx=4)
            ad.grid_columnconfigure(0, weight=1)

            ae = ctk.CTkLabel(
                ad,
                text=ac["name"],
                font=("Times New Roman", 16, "bold"),
                text_color=e,
                fg_color="#FFFFFF",
                anchor="w"
            )
            ae.grid(row=0, column=0, sticky="ew", padx=16, pady=(12, 4))

            af = ctk.CTkLabel(
                ad,
                text="Время приготовления: " + str(ac["time"]) + " минут   |   Количество порций: " + str(ac["portions"]),
                font=("Times New Roman", 13),
                text_color=e,
                fg_color="#FFFFFF",
                anchor="w",
                justify="left"
            )
            af.grid(row=1, column=0, sticky="ew", padx=16, pady=2)

            ag = ctk.CTkLabel(
                ad,
                text="Продукты: " + ", ".join(ac["ingredients"]),
                font=("Times New Roman", 13),
                text_color=e,
                fg_color="#FFFFFF",
                anchor="w",
                justify="left",
                wraplength=680
            )
            ag.grid(row=2, column=0, sticky="ew", padx=16, pady=2)

            ah = ctk.CTkLabel(
                ad,
                text="Приготовление: " + ac["steps"],
                font=("Times New Roman", 13),
                text_color=e,
                fg_color="#FFFFFF",
                anchor="w",
                justify="left",
                wraplength=680
            )
            ah.grid(row=3, column=0, sticky="ew", padx=16, pady=(2, 12))

            attach_card_hover(ad, [ae, af, ag, ah])
            ab = ab + 1

    def on_filter():
        ai = data_module.filter_by_product(t.get())
        fill_list(ai)

    def on_search():
        aj = data_module.search_by_name(u.get())
        fill_list(aj)

    def on_reset():
        t.delete(0, "end")
        u.delete(0, "end")
        fill_list(data_module.a)

    ctk.CTkButton(v, text="Фильтровать", width=110, fg_color=c, text_color=e, font=("Times New Roman", 13, "bold"), command=on_filter).pack(side="left", padx=3)
    ctk.CTkButton(v, text="Найти", width=85, fg_color=c, text_color=e, font=("Times New Roman", 13, "bold"), command=on_search).pack(side="left", padx=3)
    ctk.CTkButton(v, text="Сбросить", width=95, fg_color=b, text_color="#FFFFFF", font=("Times New Roman", 13, "bold"), command=on_reset).pack(side="left", padx=3)

    fill_list(data_module.a)


def show_add_view():
    # Отдельная вкладка: Добавление нового рецепта в базу
    clear_main_area()

    r = ctk.CTkLabel(
        l,
        text="Добавление нового рецепта",
        font=("Times New Roman", 18, "bold"),
        text_color=e
    )
    r.grid(row=0, column=0, sticky="w", padx=20, pady=(16, 6))

    s = ctk.CTkFrame(l, fg_color="#FFFFFF", corner_radius=14, border_width=1, border_color="#D8D2C2")
    s.grid(row=1, column=0, sticky="ew", padx=20, pady=6)
    s.grid_columnconfigure(0, weight=1)

    t = ctk.CTkLabel(s, text="Название блюда:", font=("Times New Roman", 13, "bold"), text_color=e, fg_color="#FFFFFF")
    t.grid(row=0, column=0, sticky="w", padx=16, pady=(12, 2))
    u = ctk.CTkEntry(s, placeholder_text="Например: Запеканка с творогом", font=("Times New Roman", 14), fg_color="#FAF9EE", text_color=e)
    u.grid(row=1, column=0, sticky="ew", padx=16, pady=(0, 6))

    v = ctk.CTkLabel(s, text="Время приготовления в минутах:", font=("Times New Roman", 13, "bold"), text_color=e, fg_color="#FFFFFF")
    v.grid(row=2, column=0, sticky="w", padx=16, pady=(4, 2))
    w = ctk.CTkEntry(s, placeholder_text="Целое число больше нуля (например: 25)", font=("Times New Roman", 14), fg_color="#FAF9EE", text_color=e)
    w.grid(row=3, column=0, sticky="ew", padx=16, pady=(0, 6))

    x = ctk.CTkLabel(s, text="Количество порций:", font=("Times New Roman", 13, "bold"), text_color=e, fg_color="#FFFFFF")
    x.grid(row=4, column=0, sticky="w", padx=16, pady=(4, 2))
    y = ctk.CTkEntry(s, placeholder_text="Целое число больше нуля (например: 3)", font=("Times New Roman", 14), fg_color="#FAF9EE", text_color=e)
    y.grid(row=5, column=0, sticky="ew", padx=16, pady=(0, 6))

    z = ctk.CTkLabel(s, text="Продукты через запятую:", font=("Times New Roman", 13, "bold"), text_color=e, fg_color="#FFFFFF")
    z.grid(row=6, column=0, sticky="w", padx=16, pady=(4, 2))
    aa = ctk.CTkEntry(s, placeholder_text="Например: творог, яйцо, сахар, масло", font=("Times New Roman", 14), fg_color="#FAF9EE", text_color=e)
    aa.grid(row=7, column=0, sticky="ew", padx=16, pady=(0, 6))

    ab = ctk.CTkLabel(s, text="Способ приготовления:", font=("Times New Roman", 13, "bold"), text_color=e, fg_color="#FFFFFF")
    ab.grid(row=8, column=0, sticky="w", padx=16, pady=(4, 2))
    ac = ctk.CTkEntry(s, placeholder_text="Краткое описание шагов приготовления", font=("Times New Roman", 14), fg_color="#FAF9EE", text_color=e)
    ac.grid(row=9, column=0, sticky="ew", padx=16, pady=(0, 14))

    def on_add():
        ad = u.get().strip()
        if ad == "":
            messagebox.showwarning("Ошибка", "Введите название блюда.")
            return
        try:
            ae = int(w.get().strip())
            af = int(y.get().strip())
            if ae <= 0 or af <= 0:
                messagebox.showwarning("Ошибка", "Время приготовления и количество порций должны быть больше нуля.")
                return
        except ValueError:
            messagebox.showwarning("Ошибка", "Время приготовления и количество порций нужно вводить числами.")
            return

        ag = []
        for ah in aa.get().split(","):
            ai = ah.strip().lower()
            if ai != "":
                ag.append(ai)
        if len(ag) == 0:
            messagebox.showwarning("Ошибка", "Укажите хотя бы один продукт.")
            return

        aj = data_module.add_recipe(ad, ae, af, ag, ac.get())
        if aj:
            messagebox.showinfo("Готово", "Новый рецепт успешно добавлен в базу.")
            update_counters()
            u.delete(0, "end")
            w.delete(0, "end")
            y.delete(0, "end")
            aa.delete(0, "end")
            ac.delete(0, "end")

    def on_clear():
        u.delete(0, "end")
        w.delete(0, "end")
        y.delete(0, "end")
        aa.delete(0, "end")
        ac.delete(0, "end")

    ak = ctk.CTkFrame(l, fg_color="transparent")
    ak.grid(row=2, column=0, sticky="nw", padx=20, pady=10)
    ctk.CTkButton(ak, text="Добавить рецепт", fg_color=c, text_color=e, font=("Times New Roman", 14, "bold"), command=on_add).pack(side="left", padx=(0, 12))
    ctk.CTkButton(ak, text="Очистить поля", fg_color=b, text_color="#FFFFFF", font=("Times New Roman", 14, "bold"), command=on_clear).pack(side="left")


def show_quiz_view():
    # Вкладка 3: Подбор блюд по продуктам дома
    clear_main_area()

    r = ctk.CTkLabel(
        l,
        text="Подбор блюд по продуктам дома",
        font=("Times New Roman", 18, "bold"),
        text_color=e
    )
    r.grid(row=0, column=0, sticky="w", padx=20, pady=(16, 8))

    s = ctk.CTkScrollableFrame(l, height=150, fg_color="#FFFFFF", corner_radius=12)
    s.grid(row=1, column=0, sticky="ew", padx=20, pady=6)

    t = data_module.get_all_products()
    u = {}
    for v in t:
        w = ctk.IntVar(value=0)
        ctk.CTkCheckBox(s, text=v, variable=w, font=("Times New Roman", 14), text_color=e).pack(anchor="w", padx=12, pady=3)
        u[v] = w

    x = ctk.CTkScrollableFrame(l, fg_color="transparent", corner_radius=12)
    x.grid(row=2, column=0, sticky="nsew", padx=20, pady=6)
    x.grid_columnconfigure(0, weight=1)

    def on_check():
        for y in x.winfo_children():
            y.destroy()
        z = []
        for aa in u:
            if u[aa].get() == 1:
                z.append(aa)
        if len(z) == 0:
            ab = ctk.CTkFrame(x, fg_color="#FFFFFF", corner_radius=12, border_width=1, border_color="#D8D2C2")
            ab.grid(row=0, column=0, sticky="ew", pady=4)
            ac = ctk.CTkLabel(ab, text="Вы не выбрали ни одного продукта.", font=("Times New Roman", 14), text_color=e, fg_color="#FFFFFF")
            ac.pack(anchor="w", padx=14, pady=10)
            attach_card_hover(ab, [ac])
            return
        ad = data_module.match_home_products(z)
        if len(ad) == 0:
            ae = ctk.CTkFrame(x, fg_color="#FFFFFF", corner_radius=12, border_width=1, border_color="#D8D2C2")
            ae.grid(row=0, column=0, sticky="ew", pady=4)
            af = ctk.CTkLabel(ae, text="Из выбранных продуктов пока нельзя приготовить ни одно блюдо целиком.", font=("Times New Roman", 14), text_color=e, fg_color="#FFFFFF")
            af.pack(anchor="w", padx=14, pady=10)
            attach_card_hover(ae, [af])
            return
        ag = 0
        for ah in ad:
            ai = ctk.CTkFrame(x, fg_color="#FFFFFF", corner_radius=12, border_width=1, border_color="#D8D2C2")
            ai.grid(row=ag, column=0, sticky="ew", pady=4)
            aj = ctk.CTkLabel(
                ai,
                text=ah["name"] + " (время приготовления: " + str(ah["time"]) + " минут)",
                font=("Times New Roman", 14, "bold"),
                text_color=e,
                fg_color="#FFFFFF"
            )
            aj.pack(anchor="w", padx=14, pady=10)
            attach_card_hover(ai, [aj])
            ag = ag + 1

    ctk.CTkButton(l, text="Подобрать блюда", fg_color=c, text_color=e, font=("Times New Roman", 14, "bold"), command=on_check).grid(row=3, column=0, sticky="w", padx=20, pady=(4, 14))


def show_shopping_view():
    # Вкладка 4: Составление списка продуктов и экспорт в Excel / PDF
    clear_main_area()

    r = ctk.CTkLabel(
        l,
        text="Составление списка продуктов и экспорт",
        font=("Times New Roman", 18, "bold"),
        text_color=e
    )
    r.grid(row=0, column=0, sticky="w", padx=20, pady=(16, 8))

    s = ctk.CTkScrollableFrame(l, height=130, fg_color="#FFFFFF", corner_radius=12)
    s.grid(row=1, column=0, sticky="ew", padx=20, pady=6)

    t = {}
    for u in data_module.a:
        v = u["name"]
        w = ctk.IntVar(value=1 if v in g else 0)
        ctk.CTkCheckBox(s, text=v, variable=w, font=("Times New Roman", 14), text_color=e).pack(anchor="w", padx=12, pady=3)
        t[v] = w

    x = ctk.CTkScrollableFrame(l, fg_color="transparent", corner_radius=12)
    x.grid(row=2, column=0, sticky="nsew", padx=20, pady=6)
    x.grid_columnconfigure(0, weight=1)

    def get_current_selection():
        g.clear()
        for y in t:
            if t[y].get() == 1:
                g.append(y)
        update_counters()
        return data_module.build_shopping_list(g)

    def on_build():
        for y in x.winfo_children():
            y.destroy()
        z = get_current_selection()
        if len(z) == 0:
            aa = ctk.CTkFrame(x, fg_color="#FFFFFF", corner_radius=12, border_width=1, border_color="#D8D2C2")
            aa.grid(row=0, column=0, sticky="ew", pady=4)
            ab = ctk.CTkLabel(aa, text="Выберите хотя бы одно блюдо.", font=("Times New Roman", 14), text_color=e, fg_color="#FFFFFF")
            ab.pack(anchor="w", padx=14, pady=10)
            attach_card_hover(aa, [ab])
            return
        ac = 0
        for ad in z:
            ae = ctk.CTkFrame(x, fg_color="#FFFFFF", corner_radius=12, border_width=1, border_color="#D8D2C2")
            ae.grid(row=ac, column=0, sticky="ew", pady=4)
            af = ctk.CTkLabel(
                ae,
                text=ad + " (встречается в выбранных блюдах: " + str(z[ad]) + ")",
                font=("Times New Roman", 14),
                text_color=e,
                fg_color="#FFFFFF"
            )
            af.pack(anchor="w", padx=14, pady=10)
            attach_card_hover(ae, [af])
            ac = ac + 1

    def on_export_excel():
        ag = get_current_selection()
        if len(ag) == 0:
            messagebox.showwarning("Ошибка", "Сначала выберите блюда.")
            return
        ah = filedialog.asksaveasfilename(defaultextension=".csv", filetypes=[("Таблица Excel (CSV)", "*.csv")])
        if ah == "":
            return
        ai, aj = export_module.export_to_excel(ag, g, ah)
        if ai:
            messagebox.showinfo("Готово", aj)
        else:
            messagebox.showerror("Ошибка", aj)

    def on_export_pdf():
        ak = get_current_selection()
        if len(ak) == 0:
            messagebox.showwarning("Ошибка", "Сначала выберите блюда.")
            return
        al = filedialog.asksaveasfilename(defaultextension=".html", filetypes=[("Документ для печати в PDF (HTML)", "*.html")])
        if al == "":
            return
        am, an = export_module.export_to_pdf(ak, g, al)
        if am:
            messagebox.showinfo("Готово", an)
        else:
            messagebox.showerror("Ошибка", an)

    ao = ctk.CTkFrame(l, fg_color="transparent")
    ao.grid(row=3, column=0, sticky="w", padx=20, pady=(4, 14))
    ctk.CTkButton(ao, text="Сформировать список", fg_color=c, text_color=e, font=("Times New Roman", 13, "bold"), command=on_build).pack(side="left", padx=(0, 8))
    ctk.CTkButton(ao, text="Сохранить в Excel", fg_color=c, text_color=e, font=("Times New Roman", 13, "bold"), command=on_export_excel).pack(side="left", padx=(0, 8))
    ctk.CTkButton(ao, text="Сохранить в PDF", fg_color=b, text_color="#FFFFFF", font=("Times New Roman", 13, "bold"), command=on_export_pdf).pack(side="left")


# --- Кнопки бокового меню (отдельная вкладка добавления нового рецепта) ---
ctk.CTkButton(h, text="Рецепты", width=170, height=44, corner_radius=12, fg_color=c, text_color=e, font=("Times New Roman", 14, "bold"), command=show_recipes_view).pack(padx=12, pady=(16, 8))
ctk.CTkButton(h, text="Новый рецепт", width=170, height=44, corner_radius=12, fg_color=c, text_color=e, font=("Times New Roman", 14, "bold"), command=show_add_view).pack(padx=12, pady=8)
ctk.CTkButton(h, text="Подбор блюд", width=170, height=44, corner_radius=12, fg_color=c, text_color=e, font=("Times New Roman", 14, "bold"), command=show_quiz_view).pack(padx=12, pady=8)
ctk.CTkButton(h, text="Список продуктов", width=170, height=44, corner_radius=12, fg_color=c, text_color=e, font=("Times New Roman", 14, "bold"), command=show_shopping_view).pack(padx=12, pady=8)

# Открываем стартовый экран рецептов
show_recipes_view()

# Запуск главного цикла программы
f.mainloop()
