"""Check the Plants demo endpoints against the installed aiohttp release."""

from aiohttp import web
from aiohttp.test_utils import AioHTTPTestCase

import server


class DemoRouteTests(AioHTTPTestCase):
    async def get_application(self):
        app = web.Application()
        app.add_routes(server.routes)
        return app

    async def test_get(self):
        async with self.client.get("/plants/v1/test_get") as response:
            self.assertEqual(response.status, 200)
            self.assertEqual(await response.read(), b"")

    async def test_post(self):
        async with self.client.post("/plants/v1/test_post") as response:
            self.assertEqual(response.status, 200)
            self.assertEqual(await response.read(), b"")
