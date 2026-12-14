from Import import np, plt 

def simulation_colonie(T1, T2, lambda_):
    temps1 = [0]
    temps2 = [0]
    divisions1 = [0]
    divisions2 = [0]
    
    t = 0
    N = 0
    while True:
        attente = np.random.exponential(1/((N+1)*lambda_))
        t += attente
        if t > T1: break
        N += 1
        temps1.append(t)
        divisions1.append(N)
    temps1.append(T1)
    divisions1.append(N)
    
    t = 0
    N = 0
    while True:
        attente = np.random.exponential(1/((N+1)*lambda_))
        t += attente
        if t > T2: break
        N += 1
        temps2.append(t)
        divisions2.append(N)
    temps2.append(T2)
    divisions2.append(N) 
    
    fig, axes = plt.subplots(1,2, figsize=(11, 7)) 
    axes[0].step(temps1, divisions1, where="post")
    axes[0].set_xlabel("Temps t")
    axes[0].set_ylabel("Nombre de divisions N(t)")
    axes[0].set_title(f"Croissance de la colonie (T = {T1})")
    axes[0].grid()
    axes[1].step(temps2, divisions2, where="post")
    axes[1].set_xlabel("Temps t")
    axes[1].set_ylabel("Nombre de divisions N(t)")
    axes[1].set_title(f"Croissance de la colonie (T = {T2})")
    axes[1].grid()
    plt.tight_layout()
    plt.show()
    
lambda_ = 1.0
T1 = 15
T2 = 3
np.random.seed(2026)
simulation_colonie(T1, T2, lambda_)
