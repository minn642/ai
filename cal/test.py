#함수와 클래스를 정의한 후, 테스트 진행
from calculator import Calculator, add, sub, mul, div

#함수 테스트
print (add(10,20))
print (sub(10,20))
print (mul(10,20))
print (div(10,20))

#클래스 테스트
calc = Calculator()
print (calc.calculate(10,20,'+'))
print (calc.calculate(10,20,'-'))
print (calc.calculate(10,20,'*'))
print (calc.calculate(10,20,'/')) 