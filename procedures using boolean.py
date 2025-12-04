def is_passing_grade(mark):
    if mark >= 40:
        return True
    else:
        return False



mark = int(input("Please input your score: "))
passed = is_passing_grade(mark)
if passed:
    print(f"The passing grade was 40, your grade was {mark}, therefore you passed")

else:
    print(f"The passing grade was 40, your grade was {mark}, therefore you failed")

