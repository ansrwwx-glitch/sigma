def to_celsius(f):
    return (f - 32) * 5 / 9

def test(f):
    c = round(to_celsius(f),2)
    print(f,"градусов по Фарангейту - это",c,"градусов по Цельсию")


test(100)
test(88)
test(104)
test(112)