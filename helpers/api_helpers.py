import json
from requests import Session, Response
import allure


class ApiSession:
    def __init__(self):
        self.session = Session()

    def _send(self, method: str, url: str, **kwargs) -> Response:
        response = self.session.request(method, url, **kwargs)
        if isinstance(response.request.body, bytes):
            body = response.request.body.decode(encoding="utf-8")
        else:
            body = response.request.body
        if body is None:
            formatted_body = "(empty)"
        elif isinstance(body, str) and body.strip():
            try:
                parsed = json.loads(body)
                formatted_body = json.dumps(parsed, indent=4, ensure_ascii=False)
            except json.JSONDecodeError:
                formatted_body = body
        elif isinstance(body, (dict, list)):
            formatted_body = json.dumps(body, indent=4, ensure_ascii=False)
        else:
            formatted_body = str(body)
        allure.attach(
            body=f"Request:\n"
                 f"URL: {response.request.method} {response.request.url}\n"
                 f"Headers: {json.dumps(dict(response.request.headers), indent=4, ensure_ascii=False)}\n"
                 f"Body: {formatted_body}\n"
                 f"Response:\n"
                 f"Status code: {response.status_code}\n"
                 f"Headers: {json.dumps(dict(response.headers), indent=4, ensure_ascii=False)}\n"
                 f"Body: {json.dumps(response.json(), indent=4, ensure_ascii=False)}\n",
            name="Детальная информация о запросе в ответе",
            attachment_type=allure.attachment_type.TEXT,
        )
        return response

    def get(self, url: str, params: dict | None = None) -> Response:
        return self._send("GET", url=url, params=params)

    def post(self, url: str, params: dict | None = None, body: dict | None = None) -> Response:
        return self._send("POST", url=url, params=params, json=body)

    def put(self, url: str, params: dict | None = None, body: dict | None = None) -> Response:
        return self._send("PUT", url=url, params=params, json=body)

    def delete(self, url: str, params: dict | None = None, body: dict | None = None) -> Response:
        return self._send("DELETE", url=url, params=params, json=body)

    def close(self):
        self.session.close()

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.close()
