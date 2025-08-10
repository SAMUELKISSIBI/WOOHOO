import re
from aiohttp import ClientResponseError
from .base import Provider, normalize_headers
from ..result import Hit

class ExampleSite(Provider):
    """Gabarit à cloner pour créer vos providers."""
    name = "example_site"

    async def check(self, email: str) -> Hit:
        url = "https://httpbin.org/post"  # EXEMPLE: à remplacer par votre cible
        payload = {"email": email}
        try:
            async with self.session.post(url, json=payload, headers=normalize_headers()) as r:
                text = await r.text()
                # Heuristiques à personnaliser selon le vrai site cible
                if r.status == 200 and re.search(r"sent|email|link", text, re.I):
                    return Hit(self.name, True, "Likely exists (found typical keywords)")
                elif r.status in (400, 404):
                    return Hit(self.name, False, f"No account (HTTP {r.status})")
                else:
                    return Hit(self.name, False, f"Ambiguous ({r.status})")
        except ClientResponseError as e:
            return Hit(self.name, False, f"HTTP error {e.status}")
        except Exception as e:
            return Hit(self.name, False, f"Error: {e}")