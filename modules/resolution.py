import pulp


def resoudre_probleme(type_optimisation, c1, c2, contraintes):

    # 1. Création du problème
    if type_optimisation == "Maximisation":
        probleme = pulp.LpProblem(
            "Probleme_PL",
            pulp.LpMaximize
        )
    else:
        probleme = pulp.LpProblem(
            "Probleme_PL",
            pulp.LpMinimize
        )

    # 2. Définition des variables
    x = pulp.LpVariable("x", lowBound=0)
    y = pulp.LpVariable("y", lowBound=0)

    # 3. Fonction objectif
    probleme += c1*x + c2*y

    # 4. Ajout des contraintes
    for a, b, signe, rhs in contraintes:

        expression = a*x + b*y

        if signe == "<=":
            probleme += expression <= rhs

        elif signe == ">=":
            probleme += expression >= rhs

        elif signe == "=":
            probleme += expression == rhs

    # 5. Résolution
    probleme.solve(pulp.PULP_CBC_CMD(msg=False))

    # 6. Récupération des résultats
    statut = pulp.LpStatus[probleme.status]

    if statut == "Optimal":

        return {
            "statut": statut,
            "x": pulp.value(x),
            "y": pulp.value(y),
            "z": pulp.value(probleme.objective)
        }

    return {
        "statut": statut,
        "x": None,
        "y": None,
        "z": None
    }