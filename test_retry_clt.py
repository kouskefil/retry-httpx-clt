# Auteur : Kefil Koussonda
# Créé le : 2025-08-01

"""
   Ce test, teste que le client effectue bien 2 retries (3 appels au total)
   lorsqu'une erreur de connexion survient à chaque tentative.
   """

import pytest
from retry_clt import RetryHttpClt
import httpcore
import httpx


@pytest.mark.asyncio
async def test_retry_on_connect_error(mocker):
    client = RetryHttpClt(retries=2)

    #On simule une erreur à chaque appel à client.get()
    mock_get = mocker.patch.object(
        client.client, 'get', side_effect=httpcore.ConnectError("Connection failed")
    )

    with pytest.raises(httpcore.ConnectError):
        await client.get("https://example.com")

    assert mock_get.call_count == 3  # 1 essai + 2 retry

    await client.close()



"""
Teste que le client réussit à retourner une réponse après 2 échecs.
"""
@pytest.mark.asyncio
async def test_success_after_retry(mocker):
    client = RetryHttpClt(retries=2)

    # On simule deux échecs, puis une réussite
    mock_get = mocker.patch.object(
        client.client, 'get',
        side_effect=[
            httpcore.ConnectError("1st fail"),
            httpcore.ConnectError("2nd fail"),
            httpx.Response(200, text="Success")
        ]
    )

    response = await client.get("https://example.com")

    # On s'attend à une réponse HTTP 200 après les deux erreurs
    assert response.status_code == 200
    assert mock_get.call_count == 3

    await client.close()
