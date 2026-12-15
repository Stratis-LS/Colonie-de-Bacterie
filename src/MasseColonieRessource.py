from Import import np, plt


def simulation_masse_ressources(
    T, lambda_, X0, R0, K_R=1.0, conso=1.0, kmin=0.0
):
  """Simule la masse totale d'une colonie et l'épuisement d'une ressource R_t.

    - R_t : ressource disponible (initialement R0 >= 0).
    - K_R : constante de demi-saturation (facteur d'efficacité R / (K_R + R)).
    - conso : quantité de ressource consommée par unité de croissance de masse.
    - kmin : masse minimale optionnelle pour qu'une cellule puisse se diviser (0.0 = sans seuil).
    """
  cellules = [float(X0)]
  R = float(R0)
  t = 0.0

  temps = [0.0]
  masses_totales = [float(X0)]
  ressources = [float(R0)]
  nb_cellules = [1]

  while t < T:
    n = len(cellules)
    facteur_ressource = R / (K_R + R) if R > 0.0 else 0.0

    # Si plus aucune ressource, la croissance et les divisions s'arrêtent
    if facteur_ressource <= 1e-12:
      temps.append(T)
      masses_totales.append(sum(cellules))
      ressources.append(R)
      nb_cellules.append(n)
      break

    taux_global = max(n * lambda_ * facteur_ressource, 1e-12)
    attente = np.random.exponential(1.0 / taux_global)

    dt = min(attente, T - t)
    vitesse = facteur_ressource

    # Gain de masse de chaque cellule sur l'intervalle dt
    gain_par_cellule = dt * vitesse
    gain_total = n * gain_par_cellule

    # Limitation éventuelle par la ressource disponible
    ressource_demandee = conso * gain_total
    if ressource_demandee > R and gain_total > 0.0:
      ratio = R / ressource_demandee
      dt = dt * ratio
      gain_par_cellule = dt * vitesse
      gain_total = n * gain_par_cellule
      ressource_demandee = R

    cellules = [m + gain_par_cellule for m in cellules]
    R = max(0.0, R - ressource_demandee)
    t += dt

    # Division uniquement si l'événement complet a eu lieu avant T et avec ressource restante
    if dt == attente and t < T and R > 1e-12:
      masse_avant = sum(cellules)
      i = np.random.randint(n)
      if cellules[i] >= kmin:
        masse_fille = cellules[i] / 2.0
        cellules[i] = masse_fille
        cellules.append(masse_fille)
      masse_apres = sum(cellules)
      assert np.isclose(masse_avant, masse_apres)

    temps.append(t)
    masses_totales.append(sum(cellules))
    ressources.append(R)
    nb_cellules.append(len(cellules))

    if t >= T:
      break

  return (
      np.array(temps),
      np.array(masses_totales),
      np.array(ressources),
      np.array(nb_cellules),
  )


if __name__ == "__main__":
  lambda_ = 1.0
  X0 = 1.0
  R0 = 8.0
  K_R = 2.0
  conso = 1.0
  T = 10.0
  np.random.seed(2026)

  temps, masses, ress, pop = simulation_masse_ressources(
      T=T,
      lambda_=lambda_,
      X0=X0,
      R0=R0,
      K_R=K_R,
      conso=conso,
      kmin=0.0,
  )

  # Un seul graphique avec les deux courbes superposées
  plt.figure(figsize=(11, 7))
  plt.plot(
      temps, masses, marker="o", markersize=3, label="Masse totale M(t)"
  )
  plt.plot(
      temps, ress, color="tab:orange", linestyle="--", label="Ressource R(t)"
  )
  plt.xlabel("Temps t")
  plt.ylabel("Quantité (masse / ressource)")
  plt.title("Évolution conjointe de la masse totale et de la ressource")
  plt.legend()
  plt.grid()
  plt.show()