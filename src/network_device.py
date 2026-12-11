import logging


class NetworkDevice:
    """Represent a network device."""

    def __init__(self, hostname: str, ip: str, type: str) -> None:
        self.hostname = hostname
        self.ip = ip
        self.type = type

    def summarize(self) -> str:
        """Print and log a summary of the device."""
        summary = f"{self.hostname} ({self.type}) - {self.ip}"
        print(summary)
        logging.info(f"[DEVICE_SUMMARY]: {summary}")
        return summary
