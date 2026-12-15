from CouplageTrajectoire import instants_de_division, masse_sur_grille
from Import import np, plt

if __name__ == "__main__":
  lambda_ = 1.0
  x = 1.0
  y = 4.0
  T = 10.0
  np.random.seed(2026)

  instants = instants_de_division(T, lambda_)
  grille_fine = np.linspace(0.0, T, 4000)

  X = masse_sur_grille(instants, x, grille_fine)
  Y = masse_sur_grille(instants, y, grille_fine)

  # Identité exacte sur une réalisation : |X_t - Y_t| = |x - y| * 2^(-C_t)
  instants_arr = np.array(instants)
  C = np.array(
      [np.sum(instants_arr <= t) for t in grille_fine], dtype=np.float64
  )
  ecart_theorique = abs(x - y) * (2.0 ** (-C))
  erreur_max = np.max(np.abs(np.abs(X - Y) - ecart_theorique))
  print(
      "Plus grande erreur sur |X_t - Y_t| = |x-y| 2^(-C_t) :",
      erreur_max,
  )

  plt.figure(figsize=(11, 7))
  plt.plot(grille_fine, np.abs(X - Y), label="Écart simulé |X_t - Y_t|")
  plt.yscale("log")
  plt.xlabel("Temps t")
  plt.ylabel("|X_t - Y_t|  (échelle log)")
  plt.title("Écart entre les deux cellules (une réalisation)")
  plt.legend()
  plt.grid()
  plt.show()