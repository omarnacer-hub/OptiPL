import numpy as np
import matplotlib.pyplot as plt
from itertools import combinations


def tracer_graphique(contraintes, solution=None):

    fig, ax = plt.subplots(figsize=(10, 7))

    # Détermination des limites du graphique
    valeurs = [10]

    for a, b, signe, rhs in contraintes:
        if a != 0:
            valeurs.append(abs(rhs / a) * 1.3)
        if b != 0:
            valeurs.append(abs(rhs / b) * 1.3)

    limite = max(valeurs)

    x = np.linspace(0, limite, 500)
    y = np.linspace(0, limite, 500)

    X, Y = np.meshgrid(x, y)

    # Initialisation de la région admissible
    region = (X >= 0) & (Y >= 0)

    # Tracé des contraintes
    for i, (a, b, signe, rhs) in enumerate(contraintes):

        if b != 0:
            y_droite = (rhs - a*x) / b

            ax.plot(
                x,
                y_droite,
                label=f"Contrainte {i+1}"
            )

        elif a != 0:
            ax.axvline(
                rhs/a,
                label=f"Contrainte {i+1}"
            )

        expression = a*X + b*Y

        if signe == "<=":
            region &= expression <= rhs

        elif signe == ">=":
            region &= expression >= rhs

        elif signe == "=":
            region &= np.abs(expression-rhs) < 0.05

    # Coloration de la région admissible
    ax.contourf(
        X,
        Y,
        region.astype(int),
        levels=[0.5, 1.5],
        alpha=0.3
    )

    # Recherche des sommets admissibles
    equations = [(1, 0, 0), (0, 1, 0)]

    for a, b, signe, rhs in contraintes:
        equations.append((a, b, rhs))

    sommets = []

    for eq1, eq2 in combinations(equations, 2):

        a1, b1, c1 = eq1
        a2, b2, c2 = eq2

        determinant = a1*b2 - a2*b1

        if abs(determinant) < 1e-9:
            continue

        px = (c1*b2 - c2*b1) / determinant
        py = (a1*c2 - a2*c1) / determinant

        if px < -1e-7 or py < -1e-7:
            continue

        admissible = True

        for a, b, signe, rhs in contraintes:

            valeur = a*px + b*py

            if signe == "<=" and valeur > rhs + 1e-7:
                admissible = False

            elif signe == ">=" and valeur < rhs - 1e-7:
                admissible = False

            elif signe == "=" and abs(valeur-rhs) > 1e-7:
                admissible = False

        if admissible:
            sommets.append((px, py))

    # Affichage des sommets
    if sommets:

        sommets = list(set(sommets))

        sx, sy = zip(*sommets)

        ax.scatter(
            sx,
            sy,
            color="blue",
            s=45,
            label="Sommets admissibles",
            zorder=4
        )

    # Affichage de la solution optimale
    if solution is not None:

        if solution["statut"] == "Optimal":

            px = solution["x"]
            py = solution["y"]

            ax.scatter(
                px,
                py,
                color="red",
                marker="*",
                s=250,
                label="Solution optimale",
                zorder=5
            )

            ax.annotate(
                f"({px:.2f}, {py:.2f})",
                (px, py),
                xytext=(10, 10),
                textcoords="offset points"
            )

    # Personnalisation
    ax.set_xlim(0, limite)
    ax.set_ylim(0, limite)

    ax.set_xlabel("Variable x")
    ax.set_ylabel("Variable y")

    ax.set_title("Approche graphique du problème PL")

    ax.grid(True)
    ax.legend()

    return fig