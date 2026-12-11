# Fawry DevOps Project Submission

- [Merged GitHub PR #5](https://github.com/MohA39/Fawry_DevOps_Project/pull/5)
- [Architecture and verification guide](./gitlab-release/ARCHITECTURE.md)
- [Private GitLab application repository](https://gitlab.com/personal-lab-group7375150/flaskapp-k8s-lab)
- [Private GitLab GitOps repository](https://gitlab.com/personal-lab-group7375150/flaskapp-k8s-gitops)

## Latest release

- [Pipeline #3185611449](https://gitlab.com/personal-lab-group7375150/flaskapp-k8s-lab/-/pipelines/3185611449) passed validation, build, and publish. [The publish log](https://gitlab.com/personal-lab-group7375150/flaskapp-k8s-lab/-/jobs/18882302046) records both SHA tags and digests.
- [The automatic deploy-gitops job](https://gitlab.com/personal-lab-group7375150/flaskapp-k8s-lab/-/jobs/18882302047) received HTTP 401 from GitLab and needs a replacement GitOps token. [Fallback GitOps MR !3](https://gitlab.com/personal-lab-group7375150/flaskapp-k8s-gitops/-/merge_requests/3) was opened manually, passed Helm validation, and merged with both verified digests.
- [Latest two-node demo](https://gitlab.com/personal-lab-group7375150/flaskapp-k8s-gitops/-/jobs/18882556299) passed against the MR !3 merge commit. Both nodes were Ready and both Argo CD applications were Synced and Healthy. The job verified NodePort, Flask metrics, ingress self-heal, NetworkPolicy, and MySQL persistence.

## Recording and original end-to-end evidence

- [Final recording (Fawry-DevOps-Submission.mp4)](./Fawry-DevOps-Submission.mp4) includes the original automatic MR evidence and updated two-node recording.
- [Original passing release pipeline](https://gitlab.com/personal-lab-group7375150/flaskapp-k8s-lab/-/pipelines/3166598483) and [automatically opened, merged GitOps MR !2](https://gitlab.com/personal-lab-group7375150/flaskapp-k8s-gitops/-/merge_requests/2)

The GitLab projects, logs, and artifacts require project access. The GitHub submission page, source snapshot, and MP4 are available from Aya's fork. The hosted demo cluster runs for the duration of the job. The NFS and Prometheus add-ons have setup instructions and manifests. Their live provisioning and alert firing are outside the standard demo.
