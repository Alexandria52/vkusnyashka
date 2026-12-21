# Модуль data_module.py
# Назначение: хранение рецептов и простые функции для работы с данными.
# Авторы: Пушкова Александра Артемовна, Панова Дарья Дмитриевна
# Группа: ИСП-225т, АПОУ ВО "Вологодский Колледж Связи и Информационных Технологий"

# Переменная a: список словарей со встроенными учебными рецептами
a = [
    {
        "name": "Омлет с сыром",
        "time": 10,
        "portions": 2,
        "ingredients": ["яйцо", "молоко", "сыр", "соль", "масло"],
        "steps": "Взбить яйца с молоком и солью. Вылить на сковороду с маслом, посыпать сыром и жарить 5 минут."
    },
    {
        "name": "Овсяная каша с яблоком",
        "time": 15,
        "portions": 2,
        "ingredients": ["овсянка", "молоко", "яблоко", "сахар", "соль"],
        "steps": "Сварить овсянку на молоке с солью и сахаром. Добавить нарезанное яблоко и перемешать."
    },
    {
        "name": "Салат из огурцов и помидоров",
        "time": 10,
        "portions": 3,
        "ingredients": ["огурец", "помидор", "лук", "масло", "соль"],
        "steps": "Нарезать овощи, добавить соль и масло, аккуратно перемешать."
    },
    {
        "name": "Макароны с сыром",
        "time": 20,
        "portions": 3,
        "ingredients": ["макароны", "сыр", "масло", "соль"],
        "steps": "Отварить макароны в подсоленной воде. Слить воду, добавить масло и тертый сыр."
    },
    {
        "name": "Гречка с курицей",
        "time": 35,
        "portions": 4,
        "ingredients": ["гречка", "курица", "лук", "морковь", "масло", "соль"],
        "steps": "Обжарить курицу с луком и морковью. Добавить гречку, воду и соль, тушить до готовности."
    },
    {
        "name": "Бутерброды с сыром и помидором",
        "time": 7,
        "portions": 2,
        "ingredients": ["хлеб", "сыр", "помидор", "масло"],
        "steps": "Намазать хлеб маслом, положить ломтик сыра и кружок помидора."
    }
]

# Переменная b: список всех уникальных продуктов для теста "Что есть дома"
b = []


def get_all_products():
    # Переменная c: временный список для сбора всех продуктов
    c = []
    # Проходим по каждому рецепту и добавляем продукты без повторов
    for d in a:
        for e in d["ingredients"]:
            if e not in c:
                c.append(e)
    c.sort()
    return c


def add_recipe(f, g, h, i, j):
    # Проверка на пустое название или отсутствие ингредиентов
    if f.strip() == "" or len(i) == 0:
        return False
    # Переменная k: новый словарь рецепта
    k = {
        "name": f.strip(),
        "time": g,
        "portions": h,
        "ingredients": i,
        "steps": j.strip()
    }
    a.append(k)
    return True


def delete_recipe(l):
    # Удаление рецепта по названию
    for m in range(len(a)):
        if a[m]["name"].lower() == l.lower():
            a.pop(m)
            return True
    return False


def filter_by_product(n):
    # Поиск рецептов, содержащих указанный продукт
    o = n.strip().lower()
    p = []
    if o == "":
        return a
    for q in a:
        for r in q["ingredients"]:
            if o in r.lower():
                p.append(q)
                break
    return p


def search_by_name(s):
    # Поиск рецептов по части названия
    t = s.strip().lower()
    u = []
    if t == "":
        return a
    for v in a:
        if t in v["name"].lower():
            u.append(v)
    return u


def match_home_products(w):
    # Подбор рецептов, которые можно приготовить из имеющихся продуктов
    x = []
    for y in a:
        z = True
        for aa in y["ingredients"]:
            if aa not in w:
                z = False
                break
        if z:
            x.append(y)
    return x


def build_shopping_list(ab):
    # Составление списка покупок по списку выбранных названий блюд
    ac = {}
    for ad in a:
        if ad["name"] in ab:
            for ae in ad["ingredients"]:
                if ae in ac:
                    ac[ae] = ac[ae] + 1
                else:
                    ac[ae] = 1
    return ac
