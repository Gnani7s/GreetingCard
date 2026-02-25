def is_matching(a,b):
    if(a=='(' and b==')') or (a=='{' and b=='}') or (a=='[' and b==']'):
        return True
    else:
        return False
def is_balanced(expr):
    
    for x in expr:
        if x in ('(','{','['):
            stack.append(x)
        else:
            if not stack:
                return False
            elif is_matching(stack[-1], x)==False:
                return False
            else:
                stack.pop()
            if stack:
                return False
            else:
                return True
stack=['(','{','[',')',']','}']
print(is_balanced(stack))

