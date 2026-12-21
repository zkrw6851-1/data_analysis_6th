# 정수(int) count 변수 만들기
count = 20261209
# 실수(float) temp 변수 만들기
temp = 2026.1209
# 문자열(str) name 변수 만들기
name = "오늘날짜"
# 불리언(bool) is_ok 변수 만들기
is_ok = True

print(count)
print(temp)
print(name)
print(is_ok)

# type()으로 자료형 만들기
print("정수형 타입:", type(count))  # int
print("실수형 타입:", type(temp))  # float
print("문자열 타입:", type(name))  # str
print("불리언 타입:", type(is_ok))  # bool

# 자료형 맞히기 퀴즈
print(type(100))  # int
print(type(100.0))  # float
print(type("100"))  # str

# 문자열 숫자와 숫자 비교하기
print(1 + 1)  # 2
print("1" + "1")  # 11
print(343 + 125)  # 468
print("343" + "125")  # 343125
# print("1" + 1)  # 같은 자료형이 아니여서 불가능
# print("11" + 11)  # 같은 자료형이 아니여서 불가능

# bool 값 만들어 확인하기
print(3 > 2)  # True
print(5 == 5)  # True
print(type(3 > 2))  # bool
print(type(5 == 5))  # bool

# 변수의 자료형 변경하기
int_number = 50
print(type(int_number))  # int
float_number = 50.0
print(type(float_number))  # float
temp = "26.0"
print(type(temp))  # str

# 직접 자료형 표현하기
device_temp = 40.1
check_count = 15
device_name = "센서K"
is_normal = False
print(type(device_temp))  # float
print(type(check_count))  # int
print(type(device_name))  # str
print(type(is_normal))  # bool
