from CouplageTrajectoire import instants_de_division, masse_sur_grille
from Import import np, plt

if __name__ == "__main__":
  lambda_ = 1.0
  x = 1.0
  y = 4.0
  T = 10.0
  M = 5000
  np.random.seed(2026)

  grille = np.linspace(0.0, T, 101)
  ecarts = np.zeros((M, len(grille)), dtype=np.float64)

  for m in range(M):
    inst = instants_de_division(T, lambda_)
    Xm = masse_sur_grille(inst, x, grille)
    Ym = masse_sur_grille(inst, y, grille)
    ecarts[m, :] = np.abs(Xm - Ym)

  moyenne = ecarts.mean(axis=0)
  erreur_std = ecarts.std(axis=0, ddof=1) / np.sqrt(M)
  theorie = abs(x - y) * np.exp(-0.5 * lambda_ * grille)

  plt.figure(figsize=(11, 7))
  plt.plot(grille, moyenne, label="Monte-Carlo : moyenne de |X_t - Y_t|")
  plt.fill_between(
      grille,
      moyenne - 1.96 * erreur_std,
      moyenne + 1.96 * erreur_std,
      alpha=0.3,
      label="Intervalle de confiance à 95 %",
  )
  plt.plot(grille, theorie, "--", label="Théorie : |x-y| exp(-lambda t / 2)")
  plt.yscale("log")
  plt.xlabel("Temps t")
  plt.ylabel("E|X_t - Y_t|  (échelle log)")
  plt.title("Oubli exponentiellement rapide de la condition initiale")
  plt.legend()
  plt.grid()
  plt.show()