import pandas as pd
import spicy

def website_analyse(file_name):
    with open(file_name, 'r', encoding='utf-8') as f:
        data = pd.read_csv(f)
        pages_viewed = data['Просмотренные страницы']
        mean_pages_viewed = pages_viewed.mean()
        print(f"1) Среднее количество просмотренных страниц: {mean_pages_viewed}")
        time_in_website = data["Время на сайте (сек)"]
        time_in_website_std = time_in_website.std()
        print(f"2) Стандартное отклонение: {time_in_website_std}")
        # CV = (σ / k)∗100
        # σ – стандартное отклонение
        # k – среднее арифметическое
        CV = (time_in_website_std / time_in_website.mean())*100
        # CV = (time_in_website_std / time_in_website.mean())
        # Я думаю, должно было быть без умножения на 100, поскольку число слишком большое,
        # но перечить не буду. Просто оставлю вариант.
        if CV > 0.25:
            print("3) Высокая вариабельность", end=" ")
        elif 0.1 <= CV <= 0.25:
            print("3) Умеренная вариабельность", end=" ")
        elif CV <= 0.1:
            print("3) Слабая вариабельность", end=" ")
        print(CV)
        mobile = data[data["Тип устройства"] == "Мобильное"]
        desktop = data[data["Тип устройства"] == "Десктоп"]
        mobile = mobile["Просмотренные страницы"]
        desktop = desktop["Просмотренные страницы"]
        p_value = spicy.stats.ttest_ind(mobile, desktop)[1]
        if p_value > 0.05:
            print(f"4) Есть статистически значимая разница в количестве страниц {p_value}")
        else:
            print(f"4) Нет статистически значимой разницы {p_value}")

website_analyse("website_visits_december_2024.csv")