import logging
from pathlib import Path
from types import SimpleNamespace

from src.network_device import NetworkDevice
from src.parser_utils import parse_csv, parse_json, parse_xml, parse_yaml


def configure_logging() -> None:
    """Configure logging for the application."""
    Path("logs").mkdir(exist_ok=True)
    logging.basicConfig(
        filename="logs/lab.log",
        level=logging.INFO,
        format="%(levelname)s:%(message)s",
    )


def main() -> None:
    """Load the sample data and print the required messages."""
    devices = parse_json("data/devices.json")
    interfaces = parse_yaml("data/interfaces.yaml")
    inventory = parse_csv("data/inventory.csv")
    vlans = parse_xml("data/vlans.xml")

    for device_data in devices:
        NetworkDevice(**device_data).summarize()

    for interface_data in interfaces:
        interface = SimpleNamespace(**interface_data)
        msg = f"Interface {interface.name} is {interface.status}"
        print(msg)
        logging.info(f"INTERFACE_MSG: {msg}")

    for device_data in inventory:
        device = SimpleNamespace(**device_data)
        msg = (
            f"Device {device.hostname} is a "
            f"{device.location} {device.role}"
        )
        print(msg)
        logging.info(f"DEVICE_MSG: {msg}")

    for vlan_data in vlans:
        vlan = SimpleNamespace(**vlan_data)
        msg = f"VLAN {vlan.id} is the {vlan.name}"
        print(msg)
        logging.info(f"VLAN_MSG: {msg}")


if __name__ == "__main__":
    configure_logging()
    logging.info("[LAB1_START] [LAB1-START]")
    main()
    logging.info("[LAB1_END] [LAB1-END]")
