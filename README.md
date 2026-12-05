# Atelier — Construire une chaîne DevOps complète

Meetup DevOps & IA — UMMTO · Édition #1 · 2 heures

Ce dépôt contient une application Flask **déjà écrite et testée** (`app/`, `tests/`).
Votre mission : l'emmener jusqu'en production, en complétant les fichiers marqués `TODO`.

| Étape | Fichier(s) à compléter | Durée |
|---|---|---|
| 0. Mise en route | — | 10 min |
| 1. Conteneuriser | `Dockerfile`, `.dockerignore`, `compose.yaml` | 25 min |
| 2. Intégration continue | `.github/workflows/ci-cd.yml` (job `test`) | 20 min |
| 3. Publier sur Docker Hub | `.github/workflows/ci-cd.yml` (job `build-push`) | 15 min |
| 4. Déployer sur Minikube | `k8s/deployment.yaml`, `k8s/service.yaml` | 25 min |
| 5. Rolling update sans interruption | `k8s/deployment.yaml` + `app/main.py` | 20 min |
| Bilan | — | 5 min |

Toutes les consignes, commandes, sorties attendues et solutions sont dans le **livret d’atelier** : https://kahoulyd.github.io/meetup-atelier-starter/

Vérification rapide de l'application avant de commencer :

```bash
python -m venv .venv
# Windows : .venv\Scripts\activate    Linux/macOS : source .venv/bin/activate
pip install -r requirements-dev.txt
pytest -v      # 4 tests doivent passer
```
