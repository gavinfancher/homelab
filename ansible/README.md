# ansible

Patching for every Linux box in the homelab. `inventory.ini` contains the Tailscale IPs, so this runs
from anywhere, not just my LAN.

| Group | Hosts |
|---|---|
| `vms` | pixie, postgres, caddy |
| `k8s` | k8s-cp, k8s-w1, k8s-w2 |

The Proxmox host (`pve`) is not in the inventory. I upgrade it by hand, because rebooting it takes
down every other VM.

Run to upgrade the OS (apt upgrade, and a reboot only if the upgrade needs one):

```sh
ansible-playbook os-upgrade.yml
```

Run to upgrade the Tailscale version:

```sh
ansible-playbook tailscale-upgrade.yml
```
