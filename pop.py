def become_warrior(full_name,power):
    title = full_name + " the warrior"
    new_power = power
    return title , new_power

def main():
    test("Frodo Baggins",5)
    test("Bilbo Baggins",10)
    test("Grandalf The Grey",9000)

def test(input1,input2):
    result1,result2=become_warrior(input1,input2)
    print(result1,"имеет уревень силы:",result2)


main()