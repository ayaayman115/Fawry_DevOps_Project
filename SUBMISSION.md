# Fawry DevOps Project Submission

- [Merged GitHub PR #5](https://github.com/MohA39/Fawry_DevOps_Project/pull/5)
- [Architecture and verification guide](./gitlab-release/ARCHITECTURE.md)
- [Private GitLab application repository](https://gitlab.com/personal-lab-group7375150/flaskapp-k8s-lab)
- [Private GitLab GitOps repository](https://gitlab.com/personal-lab-group7375150/flaskapp-k8s-gitops)

## Latest passing release pipeline

- [Pipeline #3185739748](https://gitlab.com/personal-lab-group7375150/flaskapp-k8s-lab/-/pipelines/3185739748) passed Dockerfile lint, Flask tests, build, publish, and deploy-gitops. [Publish log](https://gitlab.com/personal-lab-group7375150/flaskapp-k8s-lab/-/jobs/18883162861).
- [The deploy-gitops job](https://gitlab.com/personal-lab-group7375150/flaskapp-k8s-lab/-/jobs/18883162862) used GitLab Free's short-lived CI job token and automatically opened [GitOps MR !4](https://gitlab.com/personal-lab-group7375150/flaskapp-k8s-gitops/-/merge_requests/4) for app commit `4d85a1c`. MR !4 merged into GitOps `main` at `78045de` with both image digests pinned.

## Latest passing two-node demo

- [Passing demo job #18883518707](https://gitlab.com/personal-lab-group7375150/flaskapp-k8s-gitops/-/jobs/18883518707) ran on [GitOps pipeline #3185792866](https://gitlab.com/personal-lab-group7375150/flaskapp-k8s-gitops/-/pipelines/3185792866) against the MR !4 merge commit. Both K3s nodes were Ready, and the Argo CD UI showed `flaskapp-lab` and `mysql-lab` as Synced and Healthy. The demo also verified NodePort, Flask metrics, Ingress self-heal, NetworkPolicy, and MySQL persistence.

## Recording and original end-to-end evidence

- [Final recording (Fawry-DevOps-Submission.mp4)](./Fawry-DevOps-Submission.mp4) shows the latest two-node run, both Argo CD statuses, and the MySQL persistence check.
- [Original passing release pipeline](https://gitlab.com/personal-lab-group7375150/flaskapp-k8s-lab/-/pipelines/3166598483) and [automatically opened, merged GitOps MR !2](https://gitlab.com/personal-lab-group7375150/flaskapp-k8s-gitops/-/merge_requests/2)

The GitLab projects, logs, and artifacts require project access. The GitHub submission page, source snapshot, and MP4 are available from Aya's fork. The hosted demo cluster runs for the duration of the job. The NFS and Prometheus add-ons have setup instructions and manifests. Their live provisioning and alert firing are outside the standard demo.
