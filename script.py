"PRTC"
import numpy as np
import matplotlib.pyplot as plt

def effes(x, y, u, v, mu):
 r1=np.sqrt((x-mu)*(x-mu)+y *y)
 r2=np.sqrt((x+1-mu)*(x+1-mu)+y*y)
 fu=-(1-mu)*(x-mu) / r1**3 -mu*(x+1-mu) / r2**3+x+2*v
 fv=-(1-mu)*y / r1**3-mu*y / r2**3+y-2*u
 return [fu, fv]

batata = 0.00005250000
mu=1/(1 - batata)
a0= -0.60739559520
b0= -0.77749682650
a1= 0.10833422340
b1= -0.08463997159
#Condicoes Iniciais
x =a0
y =b0
u =a1
v =b1

#Incremento temporal
dt =0.05

t =dt

#numero de interacoes

n=5000
ni =1

while ni <=n:

    for i in range(1, n+1):
 #Solucao atraves do metodo do ponto medio
        x1=x+ 0.5*dt*u
        y1=y+ 0.5*dt*v
        fu, fv= effes(x, y, u, v, mu)
        u1=u+ 0.5*dt*fu
        v1=v+ 0.5*dt*fv

        x=x+dt*u1
        y=y+dt*v1
        fu, fv= effes(x1, y1, u1, v1, mu)
        u=u+dt*fu
        v=v+dt*fv

        plt.plot(x,y, ',k' ,ms= 0.1,color="red")

        t = t +dt
        ni =ni +1
    plt.grid(True)
    plt.show()