def triple_atack(damage_one,damage_two,damage_three):
    return damage_one + damage_two + damage_three

attack_one = 2
attack_two = 4
attack_three = 3
first_triple_attack_demage = triple_atack(attack_one,attack_two,attack_three)
print("Получаем урон для",attack_one,attack_two,"и",attack_three," ")
print(first_triple_attack_demage,"очков урона нанесено!")
print("===================================")

attack_four = -1
attack_five = 10
attack_six = 5
second_triple_attack_damage = triple_atack(attack_four,attack_five,attack_six)
print("Получаем урон для",attack_four,attack_five,"и",attack_six," ")
print(second_triple_attack_damage,"очков урона нанесено!")
print("===================================")