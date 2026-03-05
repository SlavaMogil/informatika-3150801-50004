list_players = ["Маша", "Петя", "Саша", "Оля", "Кирилл", "Коля"]

# индекс середины
middle_index = len(list_players) // 2 # делим список на целые части без остатка

first_team = list_players[:middle_index]# деление на комманду первая часть
second_team = list_players[middle_index:]# деление на комманду вторая часть

print(first_team) # вывод результата
print(second_team) # вывод результата
