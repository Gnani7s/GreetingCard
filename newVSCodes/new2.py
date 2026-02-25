stack=[]
stack.append("[")
stack.append("[")
stack.append("{")
stack.append("(")
stack.append("(")
stack.append(")")
stack.append(")")
stack.append("}")
stack.append("]")
stack.append("]")
for i in range(len(stack)//2):
    if stack[i]=="[":
        if stack[-(i+1)]=="]":
            print("balanced")
        else:
            print("not balanced")
            
    elif stack[i]=="{":
        if stack[-(i+1)]=="}":
            print("balanced")
        else:
            print("not balanced")
                    
    elif stack[i]=="(":
        if stack[-(i+1)]==")":
            print("balanced")
        else:
            print("not balanced")
            
    else:
            print("not balanced")
            break