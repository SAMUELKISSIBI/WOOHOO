import hashlib
from aiohttp import ClientResponseError
from .base import Provider, normalize_headers
from ..result import Hit

class Gravatar(Provider):
    name = "gravatar"

    async def check(self, email: str) -> Hit:
        # Gravatar: si un avatar personnalisé existe, l'URL retourne 200, sinon 404 avec d=404
        h = hashlib.md5(email.strip().lower().encode('utf-8')).hexdigest()
        url = f"https://www.gravatar.com/avatar/{h}?d=404"
        try:
            async with self.session.get(url, headers=normalize_headers()) as r:
                if r.status == 200:
                    return Hit(self.name, True, "Avatar found (HTTP 200)")
                elif r.status == 404:
                    return Hit(self.name, False, "No avatar (HTTP 404)")
                else:
                    return Hit(self.name, False, f"Ambiguous status {r.status}")
        except ClientResponseError as e:
            return Hit(self.name, False, f"HTTP error {e.status}")
        except Exception as e:
            return Hit(self.name, False, f"Error: {e}")