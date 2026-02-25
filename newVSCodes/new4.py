def fun1():
    print("fun 1() called")
def fun2():
    print("Before fun 1()")
    fun1()
    print("After fun 1()")
print("before fun 2()")
fun2()
print("After fun 2()")