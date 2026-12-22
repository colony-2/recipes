"""Exercise an ordinary Go module pin against a disposable Git origin."""

import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest


class DependencyTest(unittest.TestCase):
    def test_clean_consumer_resolves_landed_hash(self):
        with tempfile.TemporaryDirectory() as scratch:
            root = Path(scratch)
            provider, consumer = root / "provider", root / "consumer"
            provider.mkdir()
            consumer.mkdir()
            module = "github.com/example/standalone"
            env = dict(os.environ, GOENV="off", GOWORK="off", GOFLAGS="", GOPROXY="direct",
                       GOSUMDB="off", GOTOOLCHAIN="local", GOMODCACHE=str(root / "modules"),
                       GOCACHE=str(root / "cache"), GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1",
                       GIT_ALLOW_PROTOCOL="file", GIT_CONFIG_COUNT="1",
                       GIT_CONFIG_KEY_0=f"url.{provider.as_uri()}.insteadOf",
                       GIT_CONFIG_VALUE_0="https://" + module)

            def run(directory, *args):
                result = subprocess.run(args, env=env, cwd=directory, capture_output=True, text=True, timeout=120)
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                return result.stdout.strip()

            (provider / "go.mod").write_text(f"module {module}\n\ngo 1.21\n")
            (provider / "client.go").write_text("package client\nconst API = 42\n")
            run(provider, "git", "init", "-q", "-b", "main")
            run(provider, "git", "add", ".")
            run(provider, "git", "-c", "user.email=provider@example.invalid", "-c", "user.name=Provider",
                "commit", "-qm", "Land compatible client")
            landed = run(provider, "git", "rev-parse", "main")
            # This uncommitted incompatible change must be invisible to the consumer.
            (provider / "client.go").write_text("package client\nconst API = -1\n")
            (consumer / "go.mod").write_text("module example.org/consumer\n\ngo 1.21\n")
            (consumer / "app.go").write_text(f'package consumer\nimport "{module}"\nvar _ [42]int = [client.API]int{{}}\n')
            resolved = json.loads(run(consumer, "go", "list", "-m", "-json", module + "@" + landed))
            self.assertEqual(resolved["Origin"]["Hash"], landed)
            run(consumer, "go", "get", module + "@" + resolved["Version"])
            installed = json.loads(run(consumer, "go", "list", "-m", "-json", module))
            self.assertEqual(installed["Version"], resolved["Version"])
            self.assertNotIn("Replace", installed)
            run(consumer, "go", "test", "./...")
