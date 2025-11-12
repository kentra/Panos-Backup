import httpx
from pydantic_settings import BaseSettings
from datetime import datetime

class DeviceState:
    def __init__(self, cfg: BaseSettings) -> None:
        self.cfg = cfg
        self.filename = f"{self.cfg.BACKUP_PATH}/{self.cfg.HOST}-{datetime.now()}"
        self.url: str = f"https://{self.cfg.HOST}/api/?type=export&category=device-state"
        self.params = {"key": self.cfg.API_KEY}

    def download_file(self):
        try:
            with httpx.stream("GET", self.url, follow_redirects=True, params=self.params) as response:
                response.raise_for_status()  # Raise an exception for bad status codes
                with open(self.filename, "wb") as f:
                    for chunk in response.iter_bytes():
                        f.write(chunk)
            print(f"File '{self.filename}' downloaded successfully from '{self.url}'.")
        except httpx.HTTPStatusError as e:
            print(f"HTTP error occurred: {e}")
        except httpx.RequestError as e:
            print(f"An error occurred while requesting {self.url}: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")


