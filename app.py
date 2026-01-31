from __future__ import annotations

import os
import socket
from datetime import datetime, timezone

from flask import Flask, jsonify, render_template


def create_app() -> Flask:
    app = Flask(__name__)

    @app.route("/")
    def index() -> str:
        now_utc = datetime.now(timezone.utc)
        return render_template(
            "index.html",
            hostname=socket.gethostname(),
            environment=os.getenv("APP_ENV", "development"),
            version=os.getenv("APP_VERSION", "0.1.0"),
            timestamp=now_utc.strftime("%Y-%m-%d %H:%M:%S UTC"),
            year=now_utc.year,
        )

    @app.route("/health")
    def health() -> tuple[dict[str, str], int]:
        return (
            {
                "status": "ok",
                "hostname": socket.gethostname(),
                "time": datetime.now(timezone.utc).isoformat(),
            },
            200,
        )

    return app


if __name__ == "__main__":
    app = create_app()
    port = int(os.getenv("PORT", "5000"))
    app.run(host="0.0.0.0", port=port)
