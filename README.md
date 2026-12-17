# homelab

In July 2025 I started down the rabbit hole of homelabbing! My day job is running an IT help desk,
and the homelab is where I learn the parts I don't get to touch at work: the servers, the network,
identity, and keeping it all running. I try to practice the idea that all compute should be
ephemeral, so machines get rebuilt from code, not by hand.

This repo is the base layer: the Proxmox host and the small pieces of infrastructure around it.
The rest lives in its own repos:

| Repo | What it is |
|---|---|
| [pixie](https://github.com/gavinfancher/pixie) | netboot a bare-metal machine and install Ubuntu without a USB stick |
| [homecloud](https://github.com/gavinfancher/homecloud) | a web page that creates VMs on the Proxmox host |
| [homek8s](https://github.com/gavinfancher/homek8s) | the k3s cluster my apps run on, deployed from git with Argo CD |
| [AD-at-home](https://github.com/gavinfancher/AD-at-home) | Windows Server Active Directory, DNS and DHCP, synced to Entra ID |
| [wishly](https://github.com/gavinfancher/wishly) | yearly email reminders, run like a production service on homek8s |
| [easydocs](https://github.com/gavinfancher/easydocs) | self-hosted markdown docs on homek8s |

Every web UI is internal, at `*.ui.gavinf.com` on my LAN and tailnet. Wishly is the one app open to
the internet, through a Cloudflare Tunnel.

## Network

| Thing | Address |
|---|---|
| LAN | 10.0.4.0/24, gateway 10.0.4.1 (UniFi) |
| Proxmox (`pve`) | 10.0.4.10, also a Tailscale subnet router for the LAN |
| k8s control plane / workers | 10.0.4.20 / .21-.22 |
| proxy (Caddy VM) | 10.0.4.61 |
| DC01 (AD, DNS for `ad.gavinf.com`) | 10.0.4.200 |

## Layout

```
pve/      fixes for the Proxmox host itself (no-subscription pop-up)
ansible/  patching every Linux box: OS upgrades and Tailscale upgrades
postgres/ the shared Postgres the apps use, with backups to Cloudflare R2 every 4 hours
infisical/ the machine identity the cluster uses to read secrets
caddy/    the front door for every web UI: *.ui.gavinf.com, Let's Encrypt wildcard, k8s apps handed to Traefik
speedtest/ speed.ui.gavinf.com, a browser speed test on homek8s (applied by hand)
dash/     dash.ui.gavinf.com, bookmarks to every service, a static page on homek8s (applied by hand)
iperf3/   command-line speed tests: a server on pve and one per k8s worker
```

| Name | Goes to | TLS from |
|---|---|---|
| `*.ad.gavinf.com` | hosts: AD, ssh, rdp, psql (DC01 zone) | each service's own |
| `*.ui.gavinf.com` | every web UI, through Caddy: `pve.ui`, and k8s apps (`nextup.ui`, `argocd.ui`, ...) handed to Traefik (DC01 zone, one `*` record) | Caddy, `*.ui.gavinf.com` ([caddy/](caddy/README.md)) |
