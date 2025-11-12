from models.config import AppConfig
from lib.panos import DeviceState


if __name__ == "__main__":
    backup = DeviceState(cfg=AppConfig())
