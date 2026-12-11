import json
import os
import re
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.parse import quote, urlencode, urlsplit
from urllib.request import Request, urlopen

import yaml


def git(*args, cwd=None):
    subprocess.run(["git", *args], cwd=cwd, check=True)


def open_merge_request(project, branch, target):
    query = urlencode({"state": "opened", "source_branch": branch, "target_branch": target})
    url = f"{os.environ['CI_API_V4_URL'].rstrip('/')}/projects/{project}/merge_requests?{query}"
    request = Request(url, headers={"JOB-TOKEN": os.environ["CI_JOB_TOKEN"]})
    with urlopen(request, timeout=20) as response:
        matches = json.load(response)
    return matches[0]["web_url"] if matches else None


def update_values(path, repository, tag, digest):
    if not re.fullmatch(r"sha256:[0-9a-f]{64}", digest):
        raise ValueError("Release image digest is invalid")
    values = yaml.safe_load(path.read_text(encoding="utf-8"))
    image = values["image"]
    if (image["repository"], image["tag"], image.get("digest")) == (repository, tag, digest):
        return False
    image.update(repository=repository, tag=tag, digest=digest)
    path.write_text(yaml.safe_dump(values, sort_keys=False), encoding="utf-8")
    return True


def main():
    url = os.environ["GITOPS_REPO_URL"]
    parsed = urlsplit(url)
    api = urlsplit(os.environ["CI_API_V4_URL"])
    if parsed.scheme != "https" or parsed.netloc != api.netloc or parsed.username or parsed.password or parsed.query or parsed.fragment:
        raise SystemExit("GITOPS_REPO_URL must be a credential-free HTTPS clone URL on the CI GitLab instance.")
    project = quote(parsed.path.strip("/").removesuffix(".git"), safe="")
    tag = os.environ["IMAGE_TAG"]
    target = os.environ["GITOPS_TARGET_BRANCH"]
    if not re.fullmatch(r"sha-[0-9a-f]{40}", tag):
        raise SystemExit("The release tag must contain the full commit SHA.")
    branch = f"deploy/flaskapp-{tag}"
    values_file = Path(os.environ["GITOPS_VALUES_FILE"])
    if values_file.is_absolute() or ".." in values_file.parts:
        raise SystemExit("GITOPS_VALUES_FILE must be relative to each chart directory.")
    existing = open_merge_request(project, branch, target)
    if existing:
        print(f"Existing GitOps merge request: {existing}", flush=True)
        return

    with TemporaryDirectory() as folder:
        root = Path(folder)
        repo = root / "repo"
        askpass = root / "askpass"
        askpass.write_text(
            '#!/bin/sh\ncase "$1" in *Username*) printf "%s\\n" gitlab-ci-token;; '
            '*) printf "%s\\n" "$CI_JOB_TOKEN";; esac\n',
            encoding="utf-8",
        )
        askpass.chmod(0o700)
        os.environ.update(GIT_ASKPASS=str(askpass), GIT_TERMINAL_PROMPT="0")
        git("-c", "credential.helper=", "clone", "--branch", target, "--single-branch", url, str(repo))
        changed = [
            update_values(
                repo / chart / values_file,
                os.environ[f"{prefix}_REPOSITORY"],
                tag,
                os.environ[f"{prefix}_DIGEST"],
            )
            for chart, prefix in (("flaskapp", "FLASK"), ("mysql", "MYSQL"))
        ]
        if not any(changed):
            print("Both target branch images already match this release.")
            return
        git("switch", "-c", branch, cwd=repo)
        git("add", "--", str(Path("flaskapp") / values_file), str(Path("mysql") / values_file), cwd=repo)
        git("-c", "user.name=GitOps CI", "-c", "user.email=gitops-ci@users.noreply.gitlab.com",
            "commit", "-m", f"deploy(flaskapp): {tag}", cwd=repo)
        ref = f"refs/heads/{branch}"
        remote_branch = subprocess.run(
            ["git", "-c", "credential.helper=", "ls-remote", "--exit-code", "origin", ref],
            cwd=repo,
            check=False,
            stdout=subprocess.DEVNULL,
        )
        if remote_branch.returncode != 2:
            remote_branch.check_returncode()
            git("-c", "credential.helper=", "fetch", "origin", ref, cwd=repo)
            git("diff", "--exit-code", "FETCH_HEAD", "HEAD", cwd=repo)
            existing = open_merge_request(project, branch, target)
            if existing:
                print(f"Existing GitOps merge request: {existing}", flush=True)
                return
            # A real push is required for GitLab to process the MR push options.
            git("switch", "--detach", "FETCH_HEAD", cwd=repo)
            git("-c", "user.name=GitOps CI", "-c", "user.email=gitops-ci@users.noreply.gitlab.com",
                "commit", "--allow-empty", "-m", "Retry GitOps merge request creation", cwd=repo)

        git("-c", "credential.helper=", "push",
            "-o", "merge_request.create",
            "-o", f"merge_request.target={target}",
            "-o", "merge_request.remove_source_branch",
            "origin", f"HEAD:{ref}", cwd=repo)

    result = open_merge_request(project, branch, target)
    if not result:
        raise SystemExit("The branch was pushed, but GitLab did not report an open merge request.")
    print(f"Opened GitOps merge request: {result}", flush=True)


if __name__ == "__main__":
    main()
