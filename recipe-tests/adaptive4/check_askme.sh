#!/usr/bin/env bash
# Exercise the actual recipe and pinned generator against its local HTTPS fixture.
set -euo pipefail
askme=${1:?Pass a local AskMe checkout containing the pinned revision}
shift
pin=$(sed -n 's|^  op: .*/question-set@\([0-9a-f]*\)$|\1|p' recipes/adaptive4/processes/askme.yaml)
[[ "$pin" =~ ^[0-9a-f]{40}$ ]]
scratch=$(mktemp -d)
cleanup() {
  if [[ -n "${stub:-}" ]]; then kill "$stub" 2>/dev/null || true; fi
  rm -rf "$scratch"
}
trap cleanup EXIT

git -C "$askme" archive "$pin" tests/integration/stub.py tests/fixtures/interview/v1/transcript.json |
  tar -x -C "$scratch"
openssl req -x509 -newkey rsa:2048 -nodes -keyout "$scratch/key.pem" -out "$scratch/cert.pem" \
  -days 1 -subj '/CN=localhost' -addext 'subjectAltName=DNS:localhost' 2>"$scratch/openssl.log" ||
  { cat "$scratch/openssl.log" >&2; exit 1; }
cat "${SSL_CERT_FILE:-/etc/ssl/certs/ca-certificates.crt}" "$scratch/cert.pem" > "$scratch/trust.pem"
export SSL_CERT_FILE="$scratch/trust.pem"

ASK_STUB_API_KEY=synthetic-key python3 -u "$scratch/tests/integration/stub.py" \
  --cert "$scratch/cert.pem" --key "$scratch/key.pem" &
stub=$!
python3 - <<'PY'
import http.client
import time

for _ in range(50):
    connection = http.client.HTTPSConnection("localhost", 8443, timeout=2)
    try:
        connection.request("HEAD", "/")
        connection.getresponse().read()
        break
    except ConnectionRefusedError:
        time.sleep(0.1)
    finally:
        connection.close()
else:
    raise SystemExit("AskMe HTTPS fixture did not start")
PY

c2j test run --include-live --file recipe-tests/adaptive4/askme-provider.live.yaml "$@"
