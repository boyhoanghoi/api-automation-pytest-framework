from typing import Any, Dict, Optional

import requests

from config.settings import BASE_URL, DEFAULT_TIMEOUT
from utils.logger import get_logger


logger = get_logger(__name__)


class APIClient:
    def __init__(self, base_url: str = BASE_URL, timeout: int = DEFAULT_TIMEOUT):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update(
            {
                "Accept": "application/json",
                "Content-Type": "application/json",
            }
        )

    def _build_url(self, endpoint: str) -> str:
        endpoint = endpoint.lstrip("/")
        return f"{self.base_url}/{endpoint}"

    def get(
        self,
        endpoint: str,
        params: Optional[Dict[str, Any]] = None,
        headers: Optional[Dict[str, str]] = None,
    ) -> requests.Response:
        url = self._build_url(endpoint)
        logger.info(f"GET {url} | params={params}")

        response = self.session.get(
            url,
            params=params,
            headers=headers,
            timeout=self.timeout,
        )

        logger.info(
            f"Response: status={response.status_code}, "
            f"time={response.elapsed.total_seconds() * 1000:.2f}ms"
        )

        return response

    def post(
        self,
        endpoint: str,
        json_body: Optional[Dict[str, Any]] = None,
        headers: Optional[Dict[str, str]] = None,
    ) -> requests.Response:
        url = self._build_url(endpoint)
        logger.info(f"POST {url} | body={json_body}")

        response = self.session.post(
            url,
            json=json_body,
            headers=headers,
            timeout=self.timeout,
        )

        logger.info(
            f"Response: status={response.status_code}, "
            f"time={response.elapsed.total_seconds() * 1000:.2f}ms"
        )

        return response

    def put(
        self,
        endpoint: str,
        json_body: Optional[Dict[str, Any]] = None,
        headers: Optional[Dict[str, str]] = None,
    ) -> requests.Response:
        url = self._build_url(endpoint)
        logger.info(f"PUT {url} | body={json_body}")

        response = self.session.put(
            url,
            json=json_body,
            headers=headers,
            timeout=self.timeout,
        )

        logger.info(
            f"Response: status={response.status_code}, "
            f"time={response.elapsed.total_seconds() * 1000:.2f}ms"
        )

        return response

    def delete(
        self,
        endpoint: str,
        headers: Optional[Dict[str, str]] = None,
    ) -> requests.Response:
        url = self._build_url(endpoint)
        logger.info(f"DELETE {url}")

        response = self.session.delete(
            url,
            headers=headers,
            timeout=self.timeout,
        )

        logger.info(
            f"Response: status={response.status_code}, "
            f"time={response.elapsed.total_seconds() * 1000:.2f}ms"
        )

        return response