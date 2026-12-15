from Import import np, plt


def simulation_masse_totale(T, lambda_, X0):
  cellules = [X0]
  t = 0.0
  temps = [0.0]
  masses_totales = [X0]
  nb_cellules = [1]

  while t < T:
    n = len(cellules)
    attente = np.random.exponential(1.0 / (n * lambda_))
    if t + attente > T:
      dt = T - t
      cellules = [m + dt for m in cellules]
      temps.append(T)
      masses_totales.append(sum(cellules))
      nb_cellules.append(n)
      break
    cellules = [m + attente for m in cellules]
    t += attente
    masse_avant = sum(cellules)
    # Division d'une cellule choisie uniformément
    i = np.random.randint(n)
    masse_fille = cellules[i] / 2.0
    cellules[i] = masse_fille
    cellules.append(masse_fille)
    masse_apres = sum(cellules)
    assert np.isclose(masse_avant, masse_apres)
    temps.append(t)
    masses_totales.append(masse_apres)
    nb_cellules.append(len(cellules))

  return temps, masses_totales, nb_cellules

lambda_ = 1.0
X0 = 1.0
T = 5.0
np.random.seed(2026)

temps, masses, population = simulation_masse_totale(T, lambda_, X0)
plt.figure(figsize=(11, 7))
plt.plot(temps, masses, marker="o")
plt.xlabel("Temps t")
plt.ylabel("Masse totale")
plt.title("Evolution de la masse totale de la colonie")
plt.grid()
plt.show()
