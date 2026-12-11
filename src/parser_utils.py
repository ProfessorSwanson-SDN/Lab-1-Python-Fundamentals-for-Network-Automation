import csv
import json
import logging
import xml.etree.ElementTree as ET

import yaml


def parse_json(file_path: str) -> list:
    """Parse JSON data, returning an empty list when it cannot be parsed."""
    try:
        with open(file_path, encoding="utf-8") as file:
            data = json.load(file)
    except FileNotFoundError as exc:
        logging.error(f"[PARSE_JSON_ERROR]: {exc}")
        return []
    except json.JSONDecodeError as exc:
        logging.error(f"[PARSE_JSON_ERROR]: {exc}")
        return []

    logging.info("[PARSE_JSON_SUCCESS]")
    return data


def parse_yaml(file_path: str) -> list:
    """Parse YAML data and return the interfaces list."""
    try:
        with open(file_path, encoding="utf-8") as file:
            data = yaml.safe_load(file)
    except FileNotFoundError as exc:
        logging.error(f"[PARSE_YAML_ERROR]: {exc}")
        return []
    except yaml.YAMLError as exc:
        logging.error(f"[PARSE_YAML_ERROR]: {exc}")
        return []

    logging.info("[PARSE_YAML_SUCCESS]")
    return data.get("interfaces", [])


def parse_xml(file_path: str) -> list:
    """Parse VLAN XML data into dictionaries."""
    try:
        root = ET.parse(file_path).getroot()
    except FileNotFoundError as exc:
        logging.error(f"[PARSE_XML_ERROR]: {exc}")
        return []
    except ET.ParseError as exc:
        logging.error(f"[PARSE_XML_ERROR]: {exc}")
        return []

    vlans = [
        {"id": vlan.findtext("id"), "name": vlan.findtext("name")}
        for vlan in root.findall("vlan")
    ]
    logging.info("[PARSE_XML_SUCCESS]")
    return vlans


def parse_csv(file_path: str) -> list:
    """Parse CSV data into dictionaries."""
    try:
        with open(file_path, newline="", encoding="utf-8") as file:
            data = list(csv.DictReader(file))
    except FileNotFoundError as exc:
        logging.error(f"[PARSE_CSV_ERROR]: {exc}")
        return []
    except csv.Error as exc:
        logging.error(f"[PARSE_CSV_ERROR]: {exc}")
        return []

    logging.info("[PARSE_CSV_SUCCESS]")
    return data
