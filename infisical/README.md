# infisical

Every app secret in the homelab lives in Infisical. The cluster reads them through the Infisical
operator, which logs in with one org-wide machine identity. How the apps use it is in homek8s
[docs/secrets.md](https://github.com/gavinfancher/homek8s/blob/main/docs/secrets.md).

## Setting the machine identity secret in k8s

Create the machine identity in Infisical first, then paste its client ID and secret here. They are
read from the prompt, so they never land in shell history or in git:

```sh
read "CID?Client ID: "
read -s "CSEC?Client secret: "; echo
kubectl -n infisical-operator-system create secret generic infisical-k8s-cluster-identity \
  --from-literal=clientId="$CID" --from-literal=clientSecret="$CSEC"
unset CID CSEC
```
