import numpy as np
import matplotlib.pyplot as plt

l1=100
c=3*(10**8)
def myfunc(v):
    g=np.array(1-(v**2/c**2))
    l=l1*(np.sqrt(g))
    print("The contacted length is:",l)
    return l
v=np.linspace(0,c,100)
print("The velocities of a particle:",v)
mymodule=myfunc(v)
plt.plot(v,mymodule)
plt.xlabel("Velocity")
plt.ylabel("Length contraction")
plt.title("Length Contracted vs Velocity")
plt.grid()
plt.show()

