#!/usr/bin/env python3
"""Collect and geographically filter the Argentine SMN's official public CAP feeds."""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import sys
from urllib.parse import urlsplit
from urllib.request import urlopen
from xml.etree import ElementTree as ET

FEEDS = (
    "https://ssl.smn.gob.ar/CAP/AR.php",
    "https://ssl.smn.gob.ar/feeds/CAP/avisocortoplazo/rss_acpCAP.xml",
)
HOSTS = {"ssl.smn.gob.ar", "www3.smn.gob.ar"}
NS = {"cap": "urn:oasis:names:tc:emergency:cap:1.2"}
BOUNDS = (-32.5, -66.0, -30.4, -64.6)


def read_xml(url):
    with urlopen(url, timeout=12) as response:
        if urlsplit(response.url).scheme != "https" or urlsplit(response.url).hostname not in HOSTS:
            raise ValueError("Destino fuera del SMN")
        data = response.read(1024 * 1024 + 1)
    if len(data) > 1024 * 1024 or b"<!DOCTYPE" in data.upper():
        raise ValueError("El documento excede el formato esperado")
    return ET.fromstring(data)


def to_ms(value):
    return int(datetime.fromisoformat(value.replace("Z", "+00:00")).timestamp() * 1000) if value else 0


def polygon(text):
    points = [tuple(round(float(number), 6) for number in pair.split(",")) for pair in text.split()]
    south, west, north, east = BOUNDS
    if len(points) < 3 or len(points) > 3000 or any(len(point) != 2 for point in points):
        return None
    latitudes, longitudes = zip(*points)
    return points if (min(latitudes) <= north and max(latitudes) >= south
                      and min(longitudes) <= east and max(longitudes) >= west) else None


def load_alert(url):
    try:
        document = read_xml(url)
        get = lambda tag: document.findtext(f"cap:{tag}", default="", namespaces=NS)
        if get("status") != "Actual" or get("scope") != "Public":
            return [], True
        if not get("sender").lower().endswith(("@smn.gob.ar", "@www.smn.gob.ar", "@smn.gov.ar")):
            return [], False
        reference = [item.split(",")[1] for item in get("references").split() if item.count(",") >= 2]
        if get("msgType") == "Cancel":
            return [dict(cancels=reference)], True
        result = []
        has_geometry = False
        for info in document.findall("cap:info", NS):
            text = lambda tag: info.findtext(f"cap:{tag}", default="", namespaces=NS)
            if text("language") and not text("language").lower().startswith("es"):
                continue
            expires = to_ms(text("expires"))
            if expires <= now_ms():
                has_geometry |= expires > 0
                continue
            nodes = info.findall("cap:area/cap:polygon", NS)
            has_geometry |= bool(nodes)
            rings = [ring for node in nodes if (ring := polygon(node.text or ""))]
            if not rings:
                continue
            result.append(dict(id=get("identifier"), replaces=reference, polygons=rings, expires=expires,
                               starts=to_ms(text("onset") or text("effective") or get("sent")),
                               title=(text("headline") or text("event") or "Alerta oficial")[:180],
                               severity=text("severity"), urgency=text("urgency"), certainty=text("certainty"), description=text("description")[:1500],
                               instruction=text("instruction")[:1600]))
        return result, has_geometry
    except (OSError, ValueError, ET.ParseError):
        return [], False


def now_ms():
    return int(datetime.now(timezone.utc).timestamp() * 1000)


def collect():
    links = set()
    successful_feeds = 0
    for feed in FEEDS:
        try:
            root = read_xml(feed)
            successful_feeds += 1
        except (OSError, ET.ParseError, ValueError):
            continue
        for item in root.findall(".//item"):
            url = (item.findtext("link") or "").strip().replace("http://", "https://", 1)
            parts = urlsplit(url)
            if parts.scheme == "https" and parts.hostname in HOSTS and parts.path.endswith(".xml"):
                links.add(url)
    if not successful_feeds or len(links) > 400:
        raise ValueError("No se pudo verificar el índice de alertas")
    with ThreadPoolExecutor(max_workers=8) as pool:
        documents = list(pool.map(load_alert, sorted(links)))
    messages = [message for items, _ in documents for message in items]
    inactive = {item for message in messages for field in ("replaces", "cancels") for item in message.get(field, [])}
    alerts = [message for message in messages if message.get("id") and message["id"] not in inactive]
    return dict(schema=1, verifiedAt=now_ms(), complete=(successful_feeds == len(FEEDS)
                and all(ok for _, ok in documents)), alerts=alerts)


if __name__ == "__main__":
    output = Path(sys.argv[1])
    output.parent.mkdir(parents=True, exist_ok=True)
    data = collect()
    temporary = output.with_suffix(".tmp")
    temporary.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
    os.replace(temporary, output)
    print(len(data["alerts"]), "alertas en la zona ampliada, índice completo:", data["complete"])
