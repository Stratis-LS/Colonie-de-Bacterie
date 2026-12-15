from Import import np, plt


def instants_de_division(T, lam):
  """Renvoie la liste des instants de division T_n <= T (durées Exp(lam) i.i.d.)."""
  temps = []
  t = 0.0
  while True:
    t += np.random.exponential(1.0 / lam)
    if t > T:
      break
    temps.append(t)
  return temps


def masse_sur_grille(instants, X0, grille):
  """Calcule la masse d'une cellule sur une grille de temps pour des instants donnés."""
  masse = float(X0)
  dernier = 0.0
  i = 0
  resultat = []

  for t in grille:
    while i < len(instants) and instants[i] <= t:
      masse = (masse + (instants[i] - dernier)) / 2.0
      dernier = instants[i]
      i += 1
    resultat.append(masse + (t - dernier))

  return np.array(resultat)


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

  plt.figure(figsize=(11, 7))
  plt.plot(grille_fine, X, label=f"X_t  (X_0 = {x})")
  plt.plot(grille_fine, Y, label=f"Y_t  (Y_0 = {y})")
  plt.xlabel("Temps t")
  plt.ylabel("Masse")
  plt.title(
      "Deux cellules couplées : mêmes instants de division, masses initiales"
      " différentes"
  )
  plt.legend()
  plt.grid()
  plt.show()