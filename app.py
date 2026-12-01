import streamlit as st

from modules.resolution import resoudre_probleme
from modules.graphique import tracer_graphique

# ==========================================
# CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="OptiPL | Recherche opérationnelle",
    page_icon="📊",
    layout="wide"
)

# ==========================================
# DESIGN CSS PROFESSIONNEL
# ==========================================

st.markdown("""
<style>

/* Arrière-plan général */
.stApp {
    background-color: #f4f7fb;
    color: #1e293b;
}

/* Zone principale */
.block-container {
    padding-top: 2.5rem;
    padding-bottom: 3rem;
    max-width: 1250px;
}

/* Barre latérale */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #142b4a 0%, #1e4268 100%);
}

[data-testid="stSidebar"] * {
    color: white !important;
}

[data-testid="stSidebar"] h1 {
    font-size: 27px;
    font-weight: 800;
    letter-spacing: 1px;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label {
    font-size: 15px;
}

/* Titres */
h1 {
    color: #17365d !important;
    font-weight: 800 !important;
}

h2, h3 {
    color: #23466b !important;
    font-weight: 700 !important;
}

/* Titres personnalisés */
.title {
    font-size: 39px;
    font-weight: 800;
    color: #17365d;
    margin-bottom: 5px;
}

.subtitle {
    font-size: 17px;
    color: #64748b;
    margin-bottom: 25px;
}

/* Séparateurs */
hr {
    border: none;
    height: 1px;
    background: #dce5ef;
    margin-top: 25px;
    margin-bottom: 25px;
}

/* Champs de saisie */
.stNumberInput input,
.stSelectbox div[data-baseweb="select"] {
    border-radius: 9px;
}

.stNumberInput input:focus {
    border-color: #159eaa;
}

/* Boutons */
.stButton > button {
    background: linear-gradient(135deg, #167d91, #159eaa);
    color: white;
    border: none;
    border-radius: 10px;
    padding: 12px 20px;
    font-weight: 700;
    font-size: 15px;
    transition: 0.2s ease;
    box-shadow: 0 4px 10px rgba(21, 158, 170, 0.18);
}

.stButton > button:hover {
    background: linear-gradient(135deg, #126879, #128b96);
    color: white;
    border: none;
    transform: translateY(-2px);
}

/* Cartes des résultats */
[data-testid="stMetric"] {
    background: white;
    padding: 22px;
    border-radius: 14px;
    border: 1px solid #e5edf5;
    box-shadow: 0 4px 15px rgba(30, 58, 95, 0.06);
}

[data-testid="stMetricLabel"] {
    color: #64748b;
    font-weight: 600;
}

[data-testid="stMetricValue"] {
    color: #167d91;
    font-weight: 800;
}

/* Messages */
[data-testid="stAlert"] {
    border-radius: 10px;
}

/* Graphique */
[data-testid="stImage"], 
.stPlotlyChart {
    border-radius: 12px;
}

/* Texte */
p, li {
    color: #475569;
    line-height: 1.7;
}

/* Formulaire et widgets */
[data-testid="stVerticalBlock"] {
    gap: 0.8rem;
}

/* Pied de page */
.footer {
    text-align: center;
    color: #94a3b8;
    font-size: 13px;
    padding-top: 30px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# BARRE LATÉRALE
# ==========================================

st.sidebar.title("📊 OptiPL")

st.sidebar.markdown(
    "Recherche opérationnelle",
)

st.sidebar.divider()

page = st.sidebar.radio(
    "Navigation",
    ["Accueil", "Résolution du PL", "À propos"]
)

st.sidebar.divider()

st.sidebar.caption("OptiPL • Version 1.0")


# ==========================================
# PAGE ACCUEIL
# ==========================================
# ==========================================
# PAGE ACCUEIL
# ==========================================

if page == "Accueil":

    st.markdown("""
    <style>
    .hero {
        background: linear-gradient(120deg, #142b4a, #167d91);
        padding: 55px 45px;
        border-radius: 20px;
        margin-bottom: 30px;
        box-shadow: 0 8px 25px rgba(20, 43, 74, 0.15);
    }

    .hero-title {
        color: white !important;
        font-size: 48px !important;
        font-weight: 900 !important;
        margin-bottom: 12px;
        letter-spacing: -1px;
    }

    .hero-subtitle {
        color: #dbeafe !important;
        font-size: 19px !important;
        line-height: 1.7;
        margin-bottom: 0;
    }

    .section-title {
        color: #17365d;
        font-size: 25px;
        font-weight: 800;
        margin-bottom: 12px;
    }

    .feature-card {
        background: white;
        padding: 27px;
        border-radius: 16px;
        border: 1px solid #e5edf5;
        box-shadow: 0 5px 18px rgba(30, 58, 95, 0.06);
        min-height: 180px;
    }

    .feature-icon {
        font-size: 34px;
        margin-bottom: 12px;
    }

    .feature-title {
        color: #17365d;
        font-size: 19px;
        font-weight: 800;
        margin-bottom: 10px;
    }

    .feature-text {
        color: #64748b;
        font-size: 15px;
        line-height: 1.7;
    }

    .welcome-label {
        color: #159eaa;
        font-size: 13px;
        font-weight: 800;
        letter-spacing: 2px;
        text-transform: uppercase;
        margin-bottom: 10px;
    }
    </style>
    """, unsafe_allow_html=True)

    # Bannière principale
    st.markdown("""
    <div class="hero">
        <div class="welcome-label">RECHERCHE OPÉRATIONNELLE</div>
        <div class="hero-title">Bienvenue sur OptiPL</div>
        <p class="hero-subtitle">
            Optimisez vos décisions grâce à la programmation linéaire.
            Modélisez, visualisez et résolvez vos problèmes
            mathématiques en toute simplicité.
        </p>
    </div>
    """, unsafe_allow_html=True)

    # Présentation
    st.markdown(
        '<div class="section-title">À propos de notre application</div>',
        unsafe_allow_html=True
    )

    st.write("""
    OptiPL est une application interactive conçue pour faciliter
    la résolution des problèmes de programmation linéaire.
    Elle combine une approche graphique et une résolution
    mathématique automatique pour vous accompagner dans
    votre analyse.
    """)

    st.write("")

    # Fonctionnalités
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">📈</div>
            <div class="feature-title">Visualisation graphique</div>
            <div class="feature-text">
                Représentez les contraintes, identifiez la région
                admissible et visualisez les solutions possibles
                à travers un graphique interactif.
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">🧮</div>
            <div class="feature-title">Résolution automatique</div>
            <div class="feature-text">
                Résolvez vos problèmes de maximisation ou de
                minimisation et obtenez rapidement les valeurs
                optimales de vos variables.
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.write("")
    st.info("💡 **Commencez dès maintenant :** accédez à « Résolution du PL » dans le menu latéral pour définir votre problème.")


# ==========================================
# PAGE RÉSOLUTION
# ==========================================

elif page == "Résolution du PL":

    st.title("🧮 Résolution d'un problème PL")

    st.markdown(
        '<p class="subtitle">Définissez votre fonction objectif et vos contraintes.</p>',
        unsafe_allow_html=True
    )

    st.divider()

    # Fonction objectif
    st.subheader("1. Fonction objectif")

    objectif = st.selectbox(
        "Type d'optimisation",
        ["Maximisation", "Minimisation"]
    )

    col1, col2 = st.columns(2)

    with col1:
        c1 = st.number_input(
            "Coefficient de x",
            value=30.0
        )

    with col2:
        c2 = st.number_input(
            "Coefficient de y",
            value=20.0
        )

    st.latex(f"Z = {c1}x + {c2}y")

    st.divider()

    # Contraintes
    st.subheader("2. Contraintes")

    n = st.number_input(
        "Nombre de contraintes",
        min_value=1,
        max_value=10,
        value=2
    )

    contraintes = []

    for i in range(int(n)):

        st.markdown(f"**Contrainte {i+1}**")

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            a = st.number_input(
                "Coefficient x",
                key=f"a{i}",
                value=1.0
            )

        with col2:
            b = st.number_input(
                "Coefficient y",
                key=f"b{i}",
                value=1.0
            )

        with col3:
            signe = st.selectbox(
                "Signe",
                ["<=", ">=", "="],
                key=f"s{i}"
            )

        with col4:
            rhs = st.number_input(
                "Second membre",
                key=f"r{i}",
                value=10.0
            )

        contraintes.append((a, b, signe, rhs))

    st.divider()

    # Résolution
    if st.button(
        "🚀 Résoudre le problème",
        use_container_width=True
    ):

        solution = resoudre_probleme(
            objectif,
            c1,
            c2,
            contraintes
        )

        st.subheader("3. Résultats")

        if solution["statut"] == "Optimal":

            st.success("✅ Solution optimale trouvée !")

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Valeur de x",
                round(solution["x"], 4)
            )

            col2.metric(
                "Valeur de y",
                round(solution["y"], 4)
            )

            col3.metric(
                "Valeur optimale Z",
                round(solution["z"], 4)
            )

            st.divider()

            st.subheader("4. Représentation graphique")

            fig = tracer_graphique(contraintes, solution)

            st.pyplot(fig, use_container_width=True)

        else:
            st.error(f"Statut : {solution['statut']}")


# ==========================================
# PAGE À PROPOS
# ==========================================

elif page == "À propos":

    st.title("À propos de OptiPL")

    st.markdown(
        '<p class="subtitle">Découvrez notre projet et les technologies utilisées.</p>',
        unsafe_allow_html=True
    )

    st.divider()

    st.subheader("Présentation")

    st.write("""
    OptiPL est une application développée dans le cadre
    d'un projet de recherche opérationnelle.

    Elle permet de résoudre des problèmes de programmation
    linéaire à deux variables à travers une interface interactive.
    """)

    st.subheader("Technologies utilisées")

    col1, col2 = st.columns(2)

    with col1:
        st.info("🐍 **Python** — Langage de programmation")

        st.info("🌐 **Streamlit** — Création de l'interface web")

    with col2:
        st.info("🧮 **PuLP** — Résolution des problèmes PL")

        st.info("📈 **Matplotlib & NumPy** — Représentation graphique")


# ==========================================
# FOOTER
# ==========================================

st.markdown("""
<div class="footer">
    OptiPL © 2026 — Application de programmation linéaire
</div>
""", unsafe_allow_html=True)