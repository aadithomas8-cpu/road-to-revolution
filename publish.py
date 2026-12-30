import argparse
import base64
import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path


REPOSITORY = "aadithomas8-cpu/road-to-revolution"
BRANCH = "main"
COAUTHOR = "Co-authored-by: Copilot <223556219+Copilot@users.noreply.github.com>"
PLAY_LINK = re.compile(
    r"(https://aadithomas8-cpu\.github\.io/road-to-revolution/)"
    r"(?:\?v=[^)\s]+)?"
)


def run(command, *, input_text=None):
    result = subprocess.run(
        command,
        input=input_text,
        capture_output=True,
        text=True,
    )
    if result.returncode:
        message = result.stderr.strip() or result.stdout.strip()
        raise RuntimeError(message or f"Command failed: {command[0]}")
    return result.stdout


def changed_files():
    diff = run(
        ["git", "diff", "--no-renames", "--name-status", "-z", "HEAD"]
    ).split("\0")
    changes = {}
    index = 0
    while index + 1 < len(diff):
        status, path = diff[index : index + 2]
        index += 2
        if status:
            changes[path] = "delete" if status.startswith("D") else "update"

    untracked = run(
        ["git", "ls-files", "--others", "--exclude-standard", "-z"]
    ).split("\0")
    for path in untracked:
        if path:
            changes[path] = "update"
    return changes


def reject_sensitive_paths(paths):
    sensitive_suffixes = {".key", ".pem", ".p12", ".pfx"}
    sensitive_names = {"credentials.json", "secrets.json"}
    for path in paths:
        name = Path(path).name.lower()
        if (
            name.startswith(".env")
            or name in sensitive_names
            or Path(name).suffix in sensitive_suffixes
            or "secret" in name
        ):
            raise RuntimeError(
                f"Refusing to publish a potentially sensitive file: {path}"
            )


def gh_api(endpoint, *, method="GET", payload=None):
    command = ["gh", "api"]
    if method != "GET":
        command.extend(["--method", method, "--input", "-"])
        input_text = json.dumps(payload)
    else:
        input_text = None
    command.append(endpoint)
    output = run(command, input_text=input_text)
    return json.loads(output) if output else {}


def git_blob_sha(content, object_format):
    digest = hashlib.new(object_format)
    digest.update(f"blob {len(content)}\0".encode("ascii"))
    digest.update(content)
    return digest.hexdigest()


def refresh_play_link(version):
    readme = Path("README.md")
    content = readme.read_text(encoding="utf-8")
    updated, replacements = PLAY_LINK.subn(
        rf"\1?v={version[:12]}",
        content,
        count=1,
    )
    if replacements != 1:
        raise RuntimeError("Could not find the game link in README.md.")
    if updated != content:
        readme.write_text(updated, encoding="utf-8")


def publish(message):
    os.chdir(Path(__file__).resolve().parent)
    if run(["git", "branch", "--show-current"]).strip() != BRANCH:
        raise RuntimeError(f"Check out the local {BRANCH} branch before publishing.")
    run(["gh", "auth", "status"])

    changes = changed_files()
    if not changes:
        print("No changes to publish.")
        return
    reject_sensitive_paths(changes)

    ref = gh_api(f"repos/{REPOSITORY}/git/ref/heads/{BRANCH}")
    parent_sha = ref["object"]["sha"]
    parent = gh_api(f"repos/{REPOSITORY}/git/commits/{parent_sha}")
    tree_sha = parent["tree"]["sha"]
    object_format = "sha256" if len(parent_sha) == 64 else "sha1"
    refresh_play_link(parent_sha)
    changes["README.md"] = "update"
    remote_tree = gh_api(
        f"repos/{REPOSITORY}/git/trees/{tree_sha}?recursive=1"
    )
    remote_paths = {
        entry["path"]: entry["sha"]
        for entry in remote_tree.get("tree", [])
        if entry["type"] == "blob"
    }

    entries = []
    published_paths = []
    for path, action in sorted(changes.items()):
        if action == "delete":
            if path in remote_paths:
                entries.append(
                    {
                        "path": path,
                        "mode": "100644",
                        "type": "blob",
                        "sha": None,
                    }
                )
                published_paths.append(path)
            continue

        file_path = Path(path)
        if not file_path.is_file():
            raise RuntimeError(f"Changed path is not a regular file: {path}")
        content = file_path.read_bytes()
        blob_sha = git_blob_sha(content, object_format)
        if remote_paths.get(path) == blob_sha:
            continue

        blob = gh_api(
            f"repos/{REPOSITORY}/git/blobs",
            method="POST",
            payload={
                "content": base64.b64encode(content).decode("ascii"),
                "encoding": "base64",
            },
        )
        mode = "100755" if os.access(file_path, os.X_OK) else "100644"
        entries.append(
            {"path": path, "mode": mode, "type": "blob", "sha": blob["sha"]}
        )
        published_paths.append(path)

    if remote_tree.get("truncated"):
        raise RuntimeError(
            "GitHub returned an incomplete file tree; refusing to publish."
        )

    if entries:
        new_tree = gh_api(
            f"repos/{REPOSITORY}/git/trees",
            method="POST",
            payload={"base_tree": tree_sha, "tree": entries},
        )
        if message.endswith(COAUTHOR):
            commit_message = message
        else:
            commit_message = f"{message.rstrip()}\n\n{COAUTHOR}"
        commit = gh_api(
            f"repos/{REPOSITORY}/git/commits",
            method="POST",
            payload={
                "message": commit_message,
                "tree": new_tree["sha"],
                "parents": [parent_sha],
            },
        )
        gh_api(
            f"repos/{REPOSITORY}/git/refs/heads/{BRANCH}",
            method="PATCH",
            payload={"sha": commit["sha"], "force": False},
        )
        print(f"Published {len(published_paths)} file(s) in {commit['sha'][:12]}.")
    else:
        print("These changes already match GitHub.")

    if changes:
        run(["git", "add", "--", *changes])
        local_message = f"{message.rstrip()}\n\n{COAUTHOR}"
        run(
            [
                "git",
                "-c",
                "user.name=Copilot",
                "-c",
                "user.email=223556219+Copilot@users.noreply.github.com",
                "commit",
                "-m",
                local_message,
            ]
        )
        print("Recorded the published changes in the local repository.")
    if entries:
        print("GitHub Actions will deploy the website from main automatically.")


def main():
    parser = argparse.ArgumentParser(
        description="Publish local changes to GitHub and trigger the Pages deploy."
    )
    parser.add_argument(
        "-m",
        "--message",
        default="Publish game updates",
        help="Commit message (default: %(default)s)",
    )
    args = parser.parse_args()
    try:
        publish(args.message)
    except (OSError, RuntimeError, subprocess.SubprocessError) as error:
        print(f"Publish failed: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
