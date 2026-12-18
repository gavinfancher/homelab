import httpx
import ipaddress
import json
import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv('TS_KEY')
tailnet_id = os.getenv('TAILNET_ID')

r = httpx.get(
    f'https://api.tailscale.com/api/v2/tailnet/{tailnet_id}/devices',
    headers={
      'Authorization': f'Bearer {api_key}'
    }
)

r.raise_for_status()

fields = ["hostname", "os", "clientVersion", "updateAvailable"]
devices = []
for device in r.json()["devices"]:
    d = {"name": device.get("name", "").split(".")[0]}
    d.update({k: device.get(k) for k in fields})
    d["ipv4"] = next(
        (a for a in device.get("addresses", []) if ipaddress.ip_address(a).version == 4),
        None,
    )
    devices.append(d)

with open('devices-03.json', 'w') as f:
    json.dump(devices, f, indent=2)
