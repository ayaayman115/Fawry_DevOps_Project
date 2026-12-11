# Flask and MySQL release architecture

## Source and delivery

GitLab hosts the app pipeline and Argo CD manifests in two private projects. The protected app default branch runs a Dockerfile lint and pytest validation, builds both container images, and publishes them to the private registry under full commit SHA tags. The deploy-gitops job uses its short-lived GitLab job token to push a release branch and open a merge request in the separate GitOps repository. The GitOps allowlist grants only the Flask project cross-project repository access and merge-request read access. The MR stores each image's digest so the deployment resolves to the reviewed binary.

    App commit -> Validate -> Build -> Publish -> GitOps merge request
                         Private registry <- images     |
                                                        Merge
                                                          |
                                                 Argo CD reconciles
                                                   Flask and MySQL

Each Argo CD Application tracks its respective Helm chart on GitOps main, with automatic sync and self-healing. Argo gets a read-only Git credential. Kubelet uses the registry-pull Secret to fetch the images. Git stores Secret names and references.

## Runtime and storage

The lab runs one K3s server and one K3s agent. Ingress-nginx routes /flask to the flask-service ClusterIP. The lab also exposes the app on NodePort 30080. Flask's liveness and startup probes check HTTP availability and its readiness probe checks the MySQL schema. The designated debug pod exercises the service. The MySQL policy allows TCP 3306 from Flask and denies the debug pod. A namespace LimitRange provides defaults for containers without resources configured.

Flask reads and writes wishes through stored procedures using a dedicated MySQL account. The StatefulSet claims a PVC, and the entrypoint creates the schema only on an empty volume. The default StorageClass is local-path. That volume survives pod replacement on the same node. An optional NFS CSI StorageClass can provision storage on a reachable NFS export in a standalone lab.

## Verification and operations

The hosted GitLab demo starts a temporary two-node cluster and tears it down when the job exits. It checks the Argo revision, health and sync, curls NodePort, captures the browser and Argo UI, tests database persistence across pod replacement, checks Ingress self-heal, and inspects logs for the generated MySQL credentials. A persistent installation uses two Linux nodes and the same manifests. See the [bootstrap guide](gitops/README.md).

Optional monitoring uses a Prometheus ServiceMonitor to scrape the Flask service. The rule bundle covers prolonged unready pods and elevated Flask 5xx rates. The bootstrap guide describes how to install the operator, enable scrape access, and exercise the alerts separately.
