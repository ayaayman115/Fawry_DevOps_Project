# Fawry DevOps Project Submission

- [Merged GitHub PR #5](https://github.com/MohA39/Fawry_DevOps_Project/pull/5)
- [Architecture and verification guide](./gitlab-release/ARCHITECTURE.md)
- [Private GitLab application repository](https://gitlab.com/personal-lab-group7375150/flaskapp-k8s-lab)
- [Private GitLab GitOps repository](https://gitlab.com/personal-lab-group7375150/flaskapp-k8s-gitops)

## Latest passing release pipeline

- [Pipeline #3185739748](https://gitlab.com/personal-lab-group7375150/flaskapp-k8s-lab/-/pipelines/3185739748) passed Dockerfile lint, Flask tests, build, publish, and deploy-gitops. [Publish log](https://gitlab.com/personal-lab-group7375150/flaskapp-k8s-lab/-/jobs/18883162861).
- [The deploy-gitops job](https://gitlab.com/personal-lab-group7375150/flaskapp-k8s-lab/-/jobs/18883162862) used GitLab Free's short-lived CI job token and automatically opened [GitOps MR !4](https://gitlab.com/personal-lab-group7375150/flaskapp-k8s-gitops/-/merge_requests/4) for app commit `4d85a1c`. The MR is open for review.

## Latest passing two-node demo

- [Demo job #18882556299](https://gitlab.com/personal-lab-group7375150/flaskapp-k8s-gitops/-/jobs/18882556299) ran against the earlier [merged GitOps MR !3](https://gitlab.com/personal-lab-group7375150/flaskapp-k8s-gitops/-/merge_requests/3). Both nodes were Ready and both Argo CD applications were Synced and Healthy. The job verified NodePort, Flask metrics, ingress self-heal, NetworkPolicy, and MySQL persistence.

## Recording and original end-to-end evidence

- [Final recording (Fawry-DevOps-Submission.mp4)](./Fawry-DevOps-Submission.mp4) includes the original automatic MR evidence and updated two-node recording.
- [Original passing release pipeline](https://gitlab.com/personal-lab-group7375150/flaskapp-k8s-lab/-/pipelines/3166598483) and [automatically opened, merged GitOps MR !2](https://gitlab.com/personal-lab-group7375150/flaskapp-k8s-gitops/-/merge_requests/2)

The GitLab projects, logs, and artifacts require project access. The GitHub submission page, source snapshot, and MP4 are available from Aya's fork. The hosted demo cluster runs for the duration of the job. The NFS and Prometheus add-ons have setup instructions and manifests. Their live provisioning and alert firing are outside the standard demo.
