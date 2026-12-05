"""Application de démonstration du Meetup DevOps & IA (UMMTO).

Un petit service web Flask volontairement simple :
  - /           page d'accueil (version, nom du pod, compteur de visites)
  - /api/info   les mêmes informations en JSON
  - /health     sonde de santé (readiness / liveness Kubernetes)
  - /metrics    métriques au format Prometheus

Le compteur de visites utilise Redis si la variable REDIS_HOST est définie
(Docker Compose). Sans Redis (Kubernetes, tests), l'application fonctionne
quand même : le compteur affiche simplement « n/a ».
"""

import os
import socket

import redis
from flask import Flask, Response, jsonify
from prometheus_client import CONTENT_TYPE_LATEST, Counter, generate_latest

# ---------------------------------------------------------------------------
# DÉMO : c'est cette ligne (et le message) que l'on modifie pendant la
# conférence avant de faire « git push ».
# ---------------------------------------------------------------------------
APP_VERSION = "1.0.0"
MESSAGE = "Bienvenue au Meetup DevOps & IA de l'UMMTO !"

REQUESTS = Counter(
    "meetup_http_requests_total",
    "Nombre de requêtes HTTP reçues",
    ["endpoint"],
)

PAGE = """<!doctype html>
<html lang="fr">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Meetup DevOps &amp; IA · UMMTO</title>
  <style>
    body {{ margin: 0; min-height: 100vh; display: grid; place-items: center;
           font-family: system-ui, sans-serif; background: #13233A; color: #F5F3EE; }}
    main {{ text-align: center; padding: 2rem; }}
    h1 {{ font-size: clamp(2rem, 5vw, 3.5rem); margin: 0 0 1rem; }}
    .version {{ display: inline-block; background: {color}; color: #13233A;
               font: 700 2rem monospace; padding: .4rem 1.4rem; border-radius: 999px; }}
    dl {{ display: grid; grid-template-columns: auto auto; gap: .4rem 1.2rem;
          justify-content: center; margin-top: 2rem; font-family: monospace; font-size: 1.2rem; }}
    dt {{ color: #8CC2EE; text-align: right; }} dd {{ margin: 0; text-align: left; }}
  </style>
</head>
<body>
  <main>
    <h1>{message}</h1>
    <p class="version">v{version}</p>
    <dl>
      <dt>pod</dt><dd>{pod}</dd>
      <dt>visites</dt><dd>{visits}</dd>
    </dl>
  </main>
</body>
</html>
"""


def _redis_client():
    """Retourne un client Redis si REDIS_HOST est défini, sinon None."""
    host = os.getenv("REDIS_HOST")
    if not host:
        return None
    return redis.Redis(
        host=host,
        port=int(os.getenv("REDIS_PORT", "6379")),
        socket_connect_timeout=1,
        socket_timeout=1,
    )


def _count_visit(store):
    """Incrémente le compteur ; ne fait jamais planter la page si Redis est absent."""
    if store is None:
        return None
    try:
        return store.incr("visits")
    except redis.RedisError:
        return None


def create_app():
    app = Flask(__name__)
    store = _redis_client()

    def info():
        return {
            "message": MESSAGE,
            "version": APP_VERSION,
            "pod": socket.gethostname(),
            "visits": _count_visit(store),
        }

    @app.get("/")
    def index():
        REQUESTS.labels(endpoint="/").inc()
        data = info()
        # La couleur change avec la version majeure.mineure : on voit la
        # nouvelle version « arriver » pendant le rolling update.
        color = "#EE8A3C" if APP_VERSION.startswith("1.0") else "#8CC2EE"
        visits = data["visits"] if data["visits"] is not None else "n/a"
        return PAGE.format(
            message=data["message"],
            version=data["version"],
            pod=data["pod"],
            visits=visits,
            color=color,
        )

    @app.get("/api/info")
    def api_info():
        REQUESTS.labels(endpoint="/api/info").inc()
        return jsonify(info())

    @app.get("/health")
    def health():
        return jsonify(status="ok", version=APP_VERSION)

    @app.get("/metrics")
    def metrics():
        return Response(generate_latest(), mimetype=CONTENT_TYPE_LATEST)

    return app


app = create_app()

if __name__ == "__main__":
    # Serveur de développement uniquement. En conteneur, c'est gunicorn qui sert l'app.
    app.run(host="0.0.0.0", port=8000, debug=True)
