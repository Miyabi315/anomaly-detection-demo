from __future__ import annotations

import argparse
import re
import tarfile
from pathlib import Path
from urllib.request import urlopen, urlretrieve

DOWNLOADS_PAGE = "https://www.mvtec.com/company/research/datasets/mvtec-ad/downloads"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Download and extract a selected MVTec AD category.")
    parser.add_argument("--category", default="hazelnut", help="Category to download, e.g. hazelnut or capsule.")
    parser.add_argument("--root", default="data/mvtec_ad", help="Directory where the extracted category is stored.")
    parser.add_argument("--raw-dir", default="data/raw", help="Directory where archives are stored.")
    return parser.parse_args()


def fetch_category_url(category: str) -> str:
    with urlopen(DOWNLOADS_PAGE) as response:  # noqa: S310
        html = response.read().decode("utf-8")

    pattern = rf'https://www\.mydrive\.ch/[^"]*{re.escape(category)}\.tar\.xz'
    match = re.search(pattern, html)
    if not match:
        raise RuntimeError(f"Could not find a download URL for category: {category}")
    return match.group(0)


def extract_archive(archive_path: Path, root: Path) -> None:
    with tarfile.open(archive_path) as tar:
        tar.extractall(root, filter="data")


def main() -> None:
    args = parse_args()
    root = Path(args.root)
    raw_dir = Path(args.raw_dir)
    category_dir = root / args.category
    archive_path = raw_dir / f"{args.category}.tar.xz"

    raw_dir.mkdir(parents=True, exist_ok=True)
    root.mkdir(parents=True, exist_ok=True)

    if (category_dir / "train").exists() and (category_dir / "test").exists():
        print(f"Dataset already prepared: {category_dir}")
        return

    if not archive_path.exists():
        url = fetch_category_url(args.category)
        print(f"Downloading {args.category} from {url}")
        urlretrieve(url, archive_path)  # noqa: S310
    else:
        print(f"Using existing archive: {archive_path}")

    print(f"Extracting {archive_path} to {root}")
    extract_archive(archive_path, root)
    print(f"Prepared dataset: {category_dir}")


if __name__ == "__main__":
    main()
