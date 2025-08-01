# Auteur : Kefil Koussonda
# Créé le : 2025-08-01
"""
   Client HTTP asynchrone résilient basé sur httpx.AsyncClient.
   Il gère automatiquement des tentatives de retry en cas d'échec de connexion.
   """

import httpx
import asyncio
import httpcore

class RetryHttpClt:
    def __init__(self, retries: int = 2, timeout: float = 10.0):
        self.retries = retries
        self.timeout = timeout
        self.client = httpx.AsyncClient(timeout=timeout)



    """
     Envoie une requête GET avec gestion de retry sur ConnectError.
    """

    async def get(self, url: str, **kwargs) -> httpx.Response:
        attempt = 0
        while True:
            try:
                # On tente d'envoyer la requête
                response = await self.client.get(url, **kwargs)
                return response
            except httpcore.ConnectError as e:
                if attempt < self.retries:
                    attempt += 1
                    await asyncio.sleep(0.5 * attempt)
                else:
                    # Si toutes les tentatives ont échoué, on remonte l'exception
                    raise e

    async def close(self):
        # <fermer proprement le client HTTP.
        await self.client.aclose()
