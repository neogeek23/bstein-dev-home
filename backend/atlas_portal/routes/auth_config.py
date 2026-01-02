from __future__ import annotations

from typing import Any
from urllib.parse import quote

from flask import jsonify, request

from .. import settings


def register(app) -> None:
    @app.route("/api/auth/config", methods=["GET"])
    def auth_config() -> Any:
        if not settings.KEYCLOAK_ENABLED:
            return jsonify({"enabled": False})

        issuer = settings.KEYCLOAK_ISSUER
        public_origin = request.host_url.rstrip("/")
        redirect_uri = quote(f"{public_origin}/", safe="")
        login_url = (
            f"{issuer}/protocol/openid-connect/auth"
            f"?client_id={quote(settings.KEYCLOAK_CLIENT_ID, safe='')}"
            f"&redirect_uri={redirect_uri}"
            f"&response_type=code"
            f"&scope=openid"
        )
        reset_url = (
            f"{issuer}/login-actions/reset-credentials"
            f"?client_id={quote(settings.KEYCLOAK_CLIENT_ID, safe='')}"
            f"&redirect_uri={redirect_uri}"
        )

        return jsonify(
            {
                "enabled": True,
                "url": settings.KEYCLOAK_URL,
                "realm": settings.KEYCLOAK_REALM,
                "client_id": settings.KEYCLOAK_CLIENT_ID,
                "login_url": login_url,
                "reset_url": reset_url,
            }
        )
