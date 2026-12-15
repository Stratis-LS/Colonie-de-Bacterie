from Import import np, plt
from MasseTotale import simulation_masse_totale

lambda_ = 1.0
X0 = 1.0
T = 5.0
nb_simulations = 2000
np.random.seed(2026)

temps_obs = np.linspace(0, T, 40)
moyennes = []

for t in temps_obs:
    valeurs = []
    for _ in range(nb_simulations):
      _, masses, _ = simulation_masse_totale(t, lambda_, X0)
      valeurs.append(masses[-1])
    moyennes.append(np.mean(valeurs))

# Formule théorique
theorie = X0 + (np.exp(lambda_ * temps_obs) - 1) / lambda_

plt.figure(figsize=(11, 7))
plt.plot(temps_obs, theorie, label="Espérance théorique")
plt.plot(temps_obs, moyennes, "--", label="Moyenne simulée")
plt.xlabel("Temps t")
plt.ylabel("Masse totale moyenne")
plt.title("Vérification de la formule de E(M_t)")
plt.legend()
plt.grid()
plt.show()
