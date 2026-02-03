def curse(weapon_demage):
    r_1 = weapon_demage * 0.5
    r_2 = weapon_demage * 0.25
    return r_1 , r_2

def test(weapon_demage):
    print("Базовый урон оружия:",float(weapon_demage))
    print("Накладываем проклятие...")
    r_1 , r_2 = curse(weapon_demage)
    print("С малым проклятием урон:",float(r_1),"ед.")
    print("С большим проклятием урон:",float(r_2),"ед.")
    print("============================================")

def main():
    test(100)
    test(500)
    test(1000)

main()