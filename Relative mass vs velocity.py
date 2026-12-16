import numpy as np
import matplotlib.pyplot as plt

m1=10
c=3*(10**8)
def myfunc(v):
    g=np.array(1-(v**2/c**2))
    m=m1/(np.sqrt(g))
    print("The relative mass is:",m)
    return m
v=np.linspace(0,c,100)
print("The velocities of a particle:",v)
mymodule=myfunc(v)
plt.plot(mymodule,v)
plt.xlabel("Relative Mass")
plt.ylabel("Velocity")
plt.title("Velocity vs Relative Mass")
plt.grid()
plt.show()

