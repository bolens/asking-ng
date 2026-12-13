#!/usr/bin/env bash
# Build and exercise the actual editor image on the dedicated packaging VM.
set -euo pipefail
root=$(git rev-parse --show-toplevel)
revision=$(git rev-parse HEAD)
if [[ -n "${CI_COMMIT_SHA:-}" && "$revision" != "$CI_COMMIT_SHA" ]]; then
    echo 'Source revision mismatch.' >&2
    exit 1
fi
work=$(mktemp -d)
image="fleet-editor-$(date +%s)-$$"
cleanup() {
    local status=$?
    if docker image inspect "$image" >/dev/null 2>&1; then
        docker image rm --force "$image" >/dev/null || status=1
    fi
    rm -rf -- "$work" || status=1
    exit "$status"
}
trap cleanup EXIT
docker build --pull --tag "$image" "$root/.devcontainer"
# The source stays untouched; the nonroot editor gets a job-owned checkout.
git -c init.templateDir= clone --quiet --no-local -- "$root" "$work/repo"
git -C "$work/repo" checkout --quiet --detach "$revision"
chown -R 1000:1000 "$work/repo"
docker run --rm --network=none --read-only \
    --cap-drop=ALL --security-opt=no-new-privileges --user 1000:1000 \
    --tmpfs /tmp:rw,nosuid,nodev,size=67108864,mode=1777 \
    --env HOME=/tmp --env XDG_CONFIG_HOME=/tmp/config \
    --env XDG_CACHE_HOME=/tmp/cache --env XDG_STATE_HOME=/tmp/state \
    --mount "type=bind,source=$work/repo,target=/workspace" \
    --workdir /workspace "$image" bash .devcontainer/post-create.sh
