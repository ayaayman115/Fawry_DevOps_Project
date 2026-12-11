# Flask Bucket List on Kubernetes

The Flask app serves a shared Bucket List at `/flask`. It uses the MySQL stored procedures from the [MySQL starter branch](https://github.com/MohA39/Fawry_DevOps_Project/tree/mysql-part). GitLab builds and publishes both images, then opens an MR against the separate GitOps repository. Argo CD deploys the merged changes.

## Repository setup

The submitted repositories are [flaskapp-k8s-lab](https://gitlab.com/personal-lab-group7375150/flaskapp-k8s-lab) and [flaskapp-k8s-gitops](https://gitlab.com/personal-lab-group7375150/flaskapp-k8s-gitops).

The [passing release pipeline](https://gitlab.com/personal-lab-group7375150/flaskapp-k8s-lab/-/pipelines/3185739748) published both images. Its [deploy-gitops job](https://gitlab.com/personal-lab-group7375150/flaskapp-k8s-lab/-/jobs/18883162862) used GitLab's short-lived CI job token to open [GitOps MR !4](https://gitlab.com/personal-lab-group7375150/flaskapp-k8s-gitops/-/merge_requests/4) with both image digests.

### Reproduce in a new GitLab namespace

- **Application repository:** create a private GitLab project named `flaskapp-k8s-lab` and push this checkout to its default branch.
- **GitOps repository:** create an empty GitLab project named `flaskapp-k8s-gitops`. Export the committed `gitlab-release/gitops/` directory as shown below. Its [README](../gitops/README.md) covers the cluster and demo.

Create both projects first. Replace the example GitLab paths and set both projects' default branches to `main`. Seed the GitOps project before starting the application release pipeline.

```bash
git subtree split --prefix=gitlab-release/gitops -b gitops-bootstrap
git remote add gitops https://gitlab.com/YOUR_GROUP/flaskapp-k8s-gitops.git
git remote add gitlab https://gitlab.com/YOUR_GROUP/flaskapp-k8s-lab.git
git push gitops gitops-bootstrap:main
# Configure CI variables and runner before the application push.
git subtree split --prefix=gitlab-release/app -b app-bootstrap
git push gitlab app-bootstrap:main
```

Protect the default branches. The application pipeline runs validation on MRs and releases only from the protected application default branch. Use a Docker executor runner configured for privileged Docker-in-Docker with the shared `/certs/client` volume described in [GitLab's TLS Docker-in-Docker setup](https://docs.gitlab.com/ci/docker/docker_in_docker/). The build job passes an image archive to publish. A runner or GitLab artifact size limit must accommodate both compressed images.

## GitLab CI/CD variables

| Variable | Value |
| --- | --- |
| `APP_SOURCE_DIR` | App source path relative to the CI checkout. Defaults to `.`; the GitHub root pipeline uses `gitlab-release/app`. |
| `IMAGE_REGISTRY` | Image path prefix without a scheme or trailing slash, such as `registry.gitlab.com/group/flaskapp-k8s-lab`. Defaults to `CI_REGISTRY_IMAGE`. |
| `REGISTRY_USER`, `REGISTRY_PASSWORD` | Publisher credentials with registry pull and push access. Store the password as masked and protected. |
| `FLASK_IMAGE_NAME`, `MYSQL_IMAGE_NAME` | Optional image path suffixes. Defaults are `flaskapp` and `flask-mysql`. |
| `GITOPS_REPO_URL` | Credential-free HTTPS Git clone URL on the same GitLab instance as the application project. |
| `GITOPS_VALUES_FILE` | Path relative to each chart. Default is `values/lab-values.yaml`. |
| `GITOPS_TARGET_BRANCH` | Target GitOps branch, default `main`. Keep both Argo Applications' `targetRevision` in sync with this setting. |

The release job uses GitLab's built-in `CI_JOB_TOKEN`. In the GitOps project's **Settings → CI/CD → Job token permissions**, allowlist the application project with **Repositories → Read and write** and **Merge requests → Read**. Enable Git pushes and cross-project pushes from allowlisted projects. The user who starts the release must also be allowed to create branches and MRs in GitOps. Keep the GitOps target branch protected. The job checks for an existing MR, pushes with GitLab's MR creation options, then verifies the MR URL. GitLab does not start a GitOps pipeline for a job-token push; the normal merge to GitOps main starts validation and makes the manual demo available.

Use a private registry repository and enable an [immutable-tag rule](https://docs.gitlab.com/user/packages/container_registry/immutable_container_tags/) matching `^sha-[0-9a-f]{40}$` where the registry supports it. Both images use the input commit's full SHA. The MR also pins each image by registry digest, so the deployed image stays fixed even on a registry without immutable-tag rules.

On a successful pipeline, open the URL printed by `deploy-gitops`. Review the two image references and merge the MR. After sync, confirm the running workloads use the same release tag.

## Local checks

```bash
python -m pip install -r flaskapp/requirements.txt pytest
python -m pytest flaskapp
hadolint flaskapp/Dockerfile database/Dockerfile

```

## Issues and fixes

- The starter SQL seeded a plaintext demo account. Removed the seed and kept the Bucket List tables and procedures. The application uses a dedicated MySQL user created by the upstream entrypoint.
- The starter probes passed a password as a command argument. MySQL now uses TCP probes, and Flask readiness checks the schema through a DB connection. Flask logs a generic database error.
- The starter hostPath volume could be mounted against different local disks after rescheduling. The default uses K3s `local-path`. The optional static volume binds to an explicitly named node.
- The existing GitHub repository provides the starter history. A GitLab app project, GitOps project, registry, and runner are required for the supplied GitLab pipeline to open a live MR.
