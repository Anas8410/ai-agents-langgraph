#type annotations
from typing import Union,Optional,Any

def square(x: Union[int, float])-> float:
    return x*x

x=5
x2=1.232 
print(square(x))

def message(name: Optional[str])-> None:
    if name is None:
        print("Hey")
    else:
        print(f"hi there, {name}!")


print(message("Sharaf"))

def message2(x: Any):
    print(x)

print(message2("swsdd"))    

# elements


