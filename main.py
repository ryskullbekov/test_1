
while True:
    red = 'красныйКРАСНЫЙredREDКрасный'
    green = 'зеленыйЗЕЛЕНЫЙgreenGREEN'
    yellow = 'жёлтыйЖЁЛТЫЙyellowYELLOW'
    data = input('Введите цвет например зеленый , красный ,жёлтый: ').lower()
    if data == 'выход':
        break
    if data in red:
        print(f'Цвет {data} стойте!')
    elif data in green:
        print(f'Цвет {green} идите!')
    elif data in yellow:
        print(f'Цвет {data} приготовьтесь')
    else:
        print(f'Вы ввели неверный запрос!')




















