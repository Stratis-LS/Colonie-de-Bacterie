from Import import np, plt


def simuler_nb_divisions(T, lambda_):
  t = 0.0
  N = 0
  while True:
    attente = np.random.exponential(1.0 / ((N + 1) * lambda_))
    t += attente
    if t > T:
      break
    N += 1
  return N


lambda_ = 1.0
T = 5.0
nb_simulations = 10000
np.random.seed(2026)

temps_observation = np.linspace(0, T, 50)
moyennes = []

for t in temps_observation:
    resultats = [simuler_nb_divisions(t, lambda_) for _ in range(nb_simulations)]
    moyennes.append(np.mean(resultats))

# Espérance théorique
theorie = np.exp(lambda_ * temps_observation) - 1

plt.figure(figsize=(11, 7))
plt.plot(temps_observation, theorie, label="Espérance théorique")
plt.plot(temps_observation, moyennes, "--", label="Moyenne simulée")
plt.xlabel("Temps t")
plt.ylabel("Nombre moyen de divisions")
plt.title("Comparaison théorie et simulation")
plt.legend()
plt.grid()
plt.show()
