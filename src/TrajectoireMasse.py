from Import import np, plt 

def trajectoire_masse(T, lam, X0):
    t = 0.0
    x = X0
    temps = [t]
    masses = [x]
    while t < T:
        E = np.random.exponential(1 / lam)
        prochain_t = t + E
        if prochain_t >= T:
            temps.append(T)
            masses.append(x + (T - t))
            break
        x_avant = x + E
        temps.append(prochain_t)
        masses.append(x_avant)
        x = x_avant / 2
        temps.append(prochain_t)
        masses.append(x)
        t = prochain_t
    plt.figure(figsize=(11, 7))
    plt.plot(temps, masses)
    plt.xlabel("Temps t")
    plt.ylabel("Masse X(t)")
    plt.title("Trajectoire de la masse d'une cellule")
    plt.grid()
    plt.show()

# Simulation
T = 15
lambda_ = 1.0
X0 = 1.0
np.random.seed(2026)
trajectoire_masse(T, lambda_, X0)
