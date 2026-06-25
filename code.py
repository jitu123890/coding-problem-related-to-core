from math import *
import matplotlib.pyplot as plt
import numpy as np

M=2
a=0.015
m=pi*a*a*M

(x,y,z)=map(float,input("Enter P(x,y,z): ").split())

r=sqrt(x*2+y2+z*2)


if r>a: 
    mu=4*pi*10**-7
    B=mu*a*2*M/(2*r*2)

    print(B,"T")

    print("Result in cylindrical coordingates:",[B,0,0])


    
#plotting B vs r for r[0.01,1]
mu_0=4*pi*10**-7 

r1=np.linspace(0.01,1,100)
B1=mu_0*a*2*M/(2*r1*2)
plt.plot(r1,B1)
plt.xlabel("r")
plt.ylabel("B")
plt.show()