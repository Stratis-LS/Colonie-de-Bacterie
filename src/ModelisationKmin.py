from Import import np, plt


def _simuler_cellule_kmin(T, lam, X0, kmin, dt_attente=None):
  """Simule une cellule avec croissance linéaire (pente 1) et division par 2
  uniquement si la masse courante est >= kmin."""
  t = 0.0
  x = float(X0)
  temps = [t]
  masses = [x]

  while t < T:
    attente = np.random.exponential(1.0 / lam)
    prochain_t = t + attente

    if prochain_t >= T:
      dt = T - t
      x = x + dt
      temps.append(T)
      masses.append(x)
      break

    # Croissance jusqu'à l'instant de division proposé
    x_avant = x + attente
    temps.append(prochain_t)
    masses.append(x_avant)

    # Subdivision conditionnée par la masse minimale kmin
    if x_avant >= kmin:
      x = x_avant / 2.0
      temps.append(prochain_t)
      masses.append(x)
    else:
      x = x_avant

    t = prochain_t

  return np.array(temps), np.array(masses)


def _simuler_colonie_kmin(T, lam, X0, kmin):
  """Simule la masse totale d'une colonie où seules les cellules de masse >= kmin
  sont éligibles à la subdivision (avec conservation de masse)."""
  cellules = [float(X0)]
  t = 0.0
  temps = [0.0]
  masses_totales = [float(X0)]

  while t < T:
    n = len(cellules)
    attente = np.random.exponential(1.0 / (n * lam))

    if t + attente > T:
      dt = T - t
      cellules = [m + dt for m in cellules]
      temps.append(T)
      masses_totales.append(sum(cellules))
      break

    # Croissance de toutes les cellules
    cellules = [m + attente for m in cellules]
    t += attente
    masse_avant = sum(cellules)

    # Cellule tirée au sort : ne se divise que si sa masse >= kmin
    i = np.random.randint(n)
    if cellules[i] >= kmin:
      masse_fille = cellules[i] / 2.0
      cellules[i] = masse_fille
      cellules.append(masse_fille)

    masse_apres = sum(cellules)
    assert np.isclose(masse_avant, masse_apres)

    temps.append(t)
    masses_totales.append(masse_apres)

  return temps, masses_totales


def _masse_sur_grille_kmin(instants, X0, grille, kmin):
  """Évalue la masse d'une cellule sur une grille en suivant des instants de division
  proposés, avec subdivision par 2 uniquement si la masse >= kmin."""
  masse = float(X0)
  dernier = 0.0
  i = 0
  resultat = []

  for t in grille:
    while i < len(instants) and instants[i] <= t:
      masse_avant = masse + (instants[i] - dernier)
      if masse_avant >= kmin:
        masse = masse_avant / 2.0
      else:
        masse = masse_avant
      dernier = instants[i]
      i += 1
    resultat.append(masse + (t - dernier))

  return np.array(resultat)


def _instants_division(T, lam):
  """Tire les instants de division proposés T_n <= T."""
  temps = []
  t = 0.0
  while True:
    t += np.random.exponential(1.0 / lam)
    if t > T:
      break
    temps.append(t)
  return temps


def modelisations_avec_kmin(
    kmin=1.5, lambda_=1.0, X0=1.0, x_couple=1.0, y_couple=4.0, T=8.0
):
  """Exécute et affiche les 3 modélisations principales avec seuil de masse kmin
  avant subdivision :
    1) Trajectoire d'une cellule
    2) Masse totale de la colonie
    3) Couplage de deux cellules (X_t, Y_t) et leur écart
    """
  # 1. Trajectoire d'une cellule avec seuil kmin
  t_cell, m_cell = _simuler_cellule_kmin(T, lambda_, X0, kmin)
  plt.figure(figsize=(11, 7))
  plt.plot(t_cell, m_cell, label=f"Masse cellule (seuil kmin = {kmin})")
  plt.axhline(
      kmin,
      color="red",
      linestyle="--",
      label=f"Masse minimale kmin = {kmin}",
  )
  plt.xlabel("Temps t")
  plt.ylabel("Masse X(t)")
  plt.title(f"1. Trajectoire d'une cellule avec seuil kmin = {kmin}")
  plt.legend()
  plt.grid()
  plt.show()

  # 2. Masse totale de la colonie avec seuil kmin
  t_col, m_col = _simuler_colonie_kmin(T, lambda_, X0, kmin)
  plt.figure(figsize=(11, 7))
  plt.plot(t_col, m_col, marker="o", markersize=4)
  plt.xlabel("Temps t")
  plt.ylabel("Masse totale")
  plt.title(f"2. Masse totale de la colonie (seuil division kmin = {kmin})")
  plt.grid()
  plt.show()

  # 3. Couplage de deux cellules avec seuil kmin
  instants = _instants_division(T, lambda_)
  grille = np.linspace(0.0, T, 2000)
  X = _masse_sur_grille_kmin(instants, x_couple, grille, kmin)
  Y = _masse_sur_grille_kmin(instants, y_couple, grille, kmin)

  fig, axes = plt.subplots(1, 2, figsize=(14, 6))

  axes[0].plot(grille, X, label=f"X_t (X_0 = {x_couple})")
  axes[0].plot(grille, Y, label=f"Y_t (Y_0 = {y_couple})")
  axes[0].axhline(
      kmin, color="red", linestyle="--", label=f"Seuil kmin = {kmin}"
  )
  axes[0].set_xlabel("Temps t")
  axes[0].set_ylabel("Masse")
  axes[0].set_title("3a. Cellules couplées avec kmin")
  axes[0].legend()
  axes[0].grid()

  axes[1].plot(grille, np.abs(X - Y))
  axes[1].set_xlabel("Temps t")
  axes[1].set_ylabel("|X_t - Y_t|")
  axes[1].set_title("3b. Écart |X_t - Y_t| avec seuil kmin")
  axes[1].grid()

  plt.tight_layout()
  plt.show()

  return {
      "cellule": (t_cell, m_cell),
      "colonie": (t_col, m_col),
      "couplage": (grille, X, Y),
  }


if __name__ == "__main__":
  np.random.seed(2026)
  modelisations_avec_kmin(
      kmin=1.5, lambda_=1.0, X0=1.0, x_couple=1.0, y_couple=4.0, T=8.0
  )