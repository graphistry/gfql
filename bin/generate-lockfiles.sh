#!/usr/bin/env bash
set -euo pipefail

# Generate hashed, cooldown-enforced lockfiles for GFQL CI, RTD, and security tooling.
#
# Usage:
#   ./bin/generate-lockfiles.sh                                    # regenerate committed locks (rtd, zizmor)
#   COOLDOWN_DAYS=6 PROFILES=test VERSIONS=3.12 ./bin/generate-lockfiles.sh
#   EXCLUDE_NEWER=2026-12-24T00:00:00Z PROFILES=rtd ./bin/generate-lockfiles.sh  # deterministic freshness check

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
REPO_ROOT="$(cd "${SCRIPT_DIR}/.." && pwd)"
cd "$REPO_ROOT"

UV_BIN="${UV_BIN:-uv}"
COOLDOWN_DAYS="${COOLDOWN_DAYS:-6}"
EXCLUDE_NEWER="${EXCLUDE_NEWER:-}"
OUTPUT_DIR="${OUTPUT_DIR:-requirements}"
PROFILES="${PROFILES:-uv rtd zizmor}"
VERSIONS="${VERSIONS:-3.12}"

mkdir -p "$OUTPUT_DIR"

if [ -n "$EXCLUDE_NEWER" ]; then
    EXCLUDE_ARGS=(--exclude-newer "$EXCLUDE_NEWER")
elif [ "$COOLDOWN_DAYS" -gt 0 ]; then
    if date -u -v -1d >/dev/null 2>&1; then
        cutoff=$(date -u -v "-${COOLDOWN_DAYS}d" +%Y-%m-%dT%H:%M:%SZ)
    else
        cutoff=$(date -u -d "${COOLDOWN_DAYS} days ago" +%Y-%m-%dT%H:%M:%SZ)
    fi
    EXCLUDE_ARGS=(--exclude-newer "$cutoff")
else
    EXCLUDE_ARGS=()
fi

for profile in $PROFILES; do
    case "$profile" in
        uv)
            "$UV_BIN" pip compile requirements/uv.in \
                --generate-hashes \
                "${EXCLUDE_ARGS[@]}" \
                -o "${OUTPUT_DIR}/uv.lock"
            ;;
        rtd)
            "$UV_BIN" pip compile docs/requirements.txt \
                --python-version 3.12 \
                --generate-hashes \
                "${EXCLUDE_ARGS[@]}" \
                -o "${OUTPUT_DIR}/rtd-py3.12.lock"
            ;;
        zizmor)
            "$UV_BIN" pip compile requirements/zizmor.in \
                --python-version 3.12 \
                --generate-hashes \
                "${EXCLUDE_ARGS[@]}" \
                -o "${OUTPUT_DIR}/zizmor-py3.12.lock"
            ;;
        test-py38)
            # Python 3.8 tests the universal wheel built on 3.12 (setuptools>=77 requires >=3.9).
            gfql_ver=$(tr -d '[:space:]' < VERSION)
            printf 'graphistry==%s\n' "$gfql_ver" | cat - requirements/test-py3.8.in | \
                "$UV_BIN" pip compile - \
                    --python-version 3.8 \
                    --generate-hashes \
                    "${EXCLUDE_ARGS[@]}" \
                    --exclude-newer-package graphistry=false \
                    -o "${OUTPUT_DIR}/test-py3.8.lock"
            ;;
        test)
            for ver in $VERSIONS; do
                "$UV_BIN" pip compile pyproject.toml \
                    --extra test \
                    --extra polars \
                    --python-version "$ver" \
                    --generate-hashes \
                    "${EXCLUDE_ARGS[@]}" \
                    --exclude-newer-package graphistry=false \
                    -o "${OUTPUT_DIR}/test-py${ver}.lock"
            done
            ;;
        plugins)
            for ver in $VERSIONS; do
                "$UV_BIN" pip compile pyproject.toml \
                    --extra test \
                    --extra polars \
                    --extra graphblas \
                    --extra igraph \
                    --extra networkx \
                    --extra networkit \
                    --python-version "$ver" \
                    --generate-hashes \
                    "${EXCLUDE_ARGS[@]}" \
                    --exclude-newer-package graphistry=false \
                    -o "${OUTPUT_DIR}/plugins-py${ver}.lock"
            done
            ;;
        *)
            echo "Unknown profile: $profile (expected uv, rtd, zizmor, test, test-py38, or plugins)" >&2
            exit 2
            ;;
    esac
done
