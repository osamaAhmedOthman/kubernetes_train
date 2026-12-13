# Kubernetes Routing Lab Notes

- **Cluster & Runtime:** Docker Desktop Kubernetes (kind, 1 node, v1.36.1) with payment-api:v1 and payment-api:v2 FastAPI apps.
- **Weight Canary:** canary: "true" + canary-weight: "30" split traffic probabilistically (~30% v2, ~70% v1).
- **Header Canary:** canary-by-header: "X-Canary" + canary-by-header-value: "always" (with canary-weight: "0") routed matching requests deterministically to 2.
- **Shadow Mirror:** 
ginx.ingress.kubernetes.io/mirror-target on payment-ingress-stable sent live responses from 1 while mirroring GET /pay requests (HTTP/1.0) to 2.
