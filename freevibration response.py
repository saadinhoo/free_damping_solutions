import math

m = float(input("mass: "))
k = float(input("spring constant: "))
c = float(input("damping constant: "))

x0 = float(input("initial position: "))
v0 = float(input("inition velocity: "))

damping_ratio = c/(2*math.sqrt(m*k))
wn = math.sqrt(k/m)

#overdamped system:
if damping_ratio > 1:
    A = 0.5*(x0+(x0*damping_ratio)/(math.sqrt((damping_ratio**2)-1))+(v0)/(wn*math.sqrt((damping_ratio**2)-1)))
    B = 0.5*(x0-(x0*damping_ratio)/(math.sqrt((damping_ratio**2)-1))-(v0)/(wn*math.sqrt((damping_ratio**2)-1)))
    s1 = wn*(damping_ratio*-1+math.sqrt((damping_ratio**2)-1))
    s2 = wn*(damping_ratio*-1-math.sqrt((damping_ratio**2)-1))
    solution = f"{A:.2f}*exp({s1:.2f}t)+{B:.2f}*exp({s2:.2f}t)"
    print(f"solution is:  {solution}")

#critical damping:
elif damping_ratio == 1:
    A = x0*wn+v0
    solution = f"(({x0:.2f}+{A:.2f}t)*exp(-{wn:.2f}t)"
    print(f"solution is:  {solution}")

#underdamped system:
elif damping_ratio < 1:
    wd = wn * math.sqrt(1 - damping_ratio ** 2)
    A = math.sqrt((x0**2)+((v0+damping_ratio*wn*x0)/wd)**2)
    B = -1*damping_ratio*wn
    phi = math.atan((wd*x0)/(v0+damping_ratio*wn*x0))
    solution = (f"{A:.2f}*exp({B:.2f}t)*sin({wd:.2f}t+{phi:.2f})")
    print(f"solution is:  {solution}")