"""Check local dependencies and prepare Docker images for the public tools."""

import argparse
from hashlib import sha256
from pathlib import Path
import shutil
import subprocess
import sys

from testing.run_tests import IMAGES, PYPY_IMAGE

ROOT = Path(__file__).resolve().parents[1]
QUALITY = ROOT / "tools" / "code_quality"


def quality_image():
    # Match the cache key used by the standalone quality runner.
    inputs = (QUALITY / "Dockerfile", QUALITY / "requirements.txt")
    digest = sha256(b"".join(path.read_bytes() for path in inputs)).hexdigest()
    return "timus-code-quality:" + digest[:16]


def prepare(docker, install, pypy):
    engine = subprocess.check_output([docker, "info", "--format", "{{.OSType}}"], text=True).strip()
    if engine != "linux":
        raise ValueError("Switch Docker to Linux containers and retry.")
    print("Docker engine: Linux", flush=True)
    cached = set(
        subprocess.check_output(
            [docker, "image", "ls", "--format", "{{.Repository}}:{{.Tag}}"], text=True
        ).splitlines()
    )
    images = [image for image, _ in IMAGES.values()]
    if pypy:
        images.append(PYPY_IMAGE)
    quality = quality_image()
    missing = False
    for image in images + [quality]:
        if image in cached:
            print("Ready:", image)
        elif not install:
            print("Missing:", image)
            missing = True
        elif image == quality:
            print("Building", image, flush=True)
            subprocess.run(
                [
                    docker,
                    "build",
                    "--platform",
                    "linux/amd64",
                    "-t",
                    quality,
                    "-f",
                    str(QUALITY / "Dockerfile"),
                    str(ROOT),
                ],
                check=True,
            )
        else:
            print("Pulling", image, flush=True)
            subprocess.run([docker, "pull", image], check=True)
    if missing:
        print("To prepare missing images, run make setup" + (" PYPY=1" if pypy else ""))
    else:
        print("Images ready. Run make test to try problem 1000.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["doctor", "setup"])
    parser.add_argument("--pypy", action="store_true", help="include the optional PyPy image")
    args = parser.parse_args()
    if sys.version_info < (3, 8):
        parser.exit(2, "Python 3.8 or later is required. Set PYTHON to the interpreter path.\n")
    print("Python:", sys.version.split()[0], flush=True)
    docker = shutil.which("docker")
    if not docker:
        parser.exit(2, "Docker was not found on PATH. See docs/TESTING.md.\n")
    try:
        prepare(docker, args.command == "setup", args.pypy)
    except subprocess.CalledProcessError as error:
        if error.cmd[1] == "info":
            parser.exit(2, "Cannot reach Docker. Start the engine and check Docker access.\n")
        parser.exit(2, f"Docker {error.cmd[1]} failed. See the Docker output above.\n")
    except (OSError, ValueError) as error:
        parser.exit(2, str(error) + "\n")


if __name__ == "__main__":
    main()
