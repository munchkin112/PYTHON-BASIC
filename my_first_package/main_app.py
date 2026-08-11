import magic_calc.basic_ops as myops
import magic_calc.advanced_ops as adv

result = myops.add(10, 5)

result1 = adv.sqrt(10)
# f-string (f")는 위 나온 result 결과값을 문자열로 출력하기 위한 장치
print(f"10 + 5 = {result}, 10의 제곱근은 {result1}입니다.")
print(f"10의 제곱근 = {result1}")
print(f"결과값은 {result} 이고, 제곱근은 {int(result1)}입니다.") #11번 셀에 int넣기 test
print(f"결과값은 {result} 이고, 제곱근은 {result1}입니다.")
print(f"제곱근은 {result1}이고, 결과값은 {result}입니다.")

