# dash

**https://dash.ui.gavinf.com**: bookmarks to every homelab service, on the LAN and tailnet only. One static
page built with Astro (no JavaScript shipped), on homek8s. Moved here from the `gavinf-dash` repo on 2026-11-29,
when `dash.gavinf.com` went away.

| | |
|---|---|
| Source | `src/pages/index.astro`: the `GROUPS` list is every card. Add a service there, and in `app.astro` (below) |
| Build | `npm run build` → `dist/index.html` and `dist/favicon.svg` (CSS inlined) |
| Runs as | a ConfigMap of `dist/` (kustomize `configMapGenerator`), served by `python -m http.server` in the pinned `python:3.12.11-slim` image. No image to build or push |
| Pod | homek8s app standard: 1 replica, `Recreate`, 30s tolerations, read-only root, only Traefik may connect |
| Reached at | `dash.ui.gavinf.com` (DC01 `ui.gavinf.com` zone → Caddy → Traefik, `*.ui` wildcard cert) |
| Managed by | hand, not Argo CD, like `speedtest/` |

**https://app.ui.gavinf.com** is the second page, `src/pages/app.astro`: a sidebar of every app, each loaded in an
iframe and kept loaded, so switching is instant. Same build, ConfigMap and pod; a Traefik middleware serves it at `/`.
Test sign-ins there, not on localhost: browsers block or separate the apps' sign-ins when the page around them is
another site. Apps marked `tab` open in a new tab, mostly because they refuse to be embedded.

```sh
dash/deploy.sh                    # npm ci, build, kubectl apply -k dash, wait for the rollout
npm --prefix dash run dev         # http://localhost:4321
kubectl -n dash get pods          # 1/1 Running
kubectl delete -k dash            # remove everything
```

A rebuilt page gets a new ConfigMap name (a hash of its contents), so applying it rolls the pod by itself.
