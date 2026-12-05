# ATELIER — Étape 1 : écrivez un Dockerfile multi-étapes optimisé.
# Remplacez chaque TODO. Solution dans le livret (section 1).

# ---- Étape 1 : installer les dépendances ----
# TODO 1 : partir de python en version FIXÉE et variante slim, nommer l'étape « builder »
FROM TODO AS builder
WORKDIR /app
# TODO 2 : copier UNIQUEMENT requirements.txt (pourquoi pas tout le code ? -> cache)

# TODO 3 : installer les dépendances sans cache pip, dans le préfixe /install
RUN TODO

# ---- Étape 2 : image d'exécution ----
# TODO 4 : repartir de la même image de base
FROM TODO
WORKDIR /app
# TODO 5 : récupérer /install depuis l'étape builder vers /usr/local

# TODO 6 : copier le dossier app/

# TODO 7 : créer un utilisateur non-root « appuser » et l'utiliser

EXPOSE 8000
# TODO 8 : lancer gunicorn sur 0.0.0.0:8000 avec l'objet app.main:app (forme JSON !)
CMD TODO
