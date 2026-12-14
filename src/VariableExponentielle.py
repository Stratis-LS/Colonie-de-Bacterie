from Import import np, plt 

lambda_ = 1.0
N = 100000
K = 32
np.random.seed(2026)

# Simulation des variables exponentielles
E = np.random.exponential(1/lambda_ , size=(N, K))

# Calcul de la somme pondérée
poids = 2.0 ** (-np.arange(1, K+1))
X_limite = np.sum(E * poids, axis=1)

# Histogramme
plt.figure(figsize=(11, 7))
plt.hist(X_limite,
         bins=64,
         density=True,
         alpha=0.64,
         edgecolor="black")
plt.xlabel("Masse")
plt.ylabel("Densité")
plt.title("Approximation de la loi limite mu")
plt.grid()
plt.show()

# Comparaison des moments théoriques et simulés
print("Espérance simulée :", np.mean(X_limite))
print("Espérance théorique :", 1/lambda_)
print("Variance simulée :", np.var(X_limite))
print("Variance théorique :", 1/(3*lambda_**2))
