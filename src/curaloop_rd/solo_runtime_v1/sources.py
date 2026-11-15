"""Provenance for real public source structures; never label edited inputs as originals."""
import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SAMPLES = {"hiv50": ("hiv-50-structures.csv", 50), "hiv1200": ("hiv-1200-structures.csv", 1200)}


def sample_catalog():
    items = []
    for key, (name, count) in SAMPLES.items():
        p = ROOT / "examples/solo-product-real" / name
        if p.is_file():
            items.append(dict(id=key, name="MoleculeNet HIV / NCI DTP AIDS Antiviral Screen", rows=count, sha256=hashlib.sha256(p.read_bytes()).hexdigest(), fields=["compound_id", "smiles"], paper="10.1039/C7SC02664A", license="CC BY 4.0 as stated by TDC", source_url="https://tdcommons.ai/single_pred_tasks/hts/#hiv", activity_included=False))
    return items


def identify_source(text):
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    for item in sample_catalog():
        if item["sha256"] == digest:
            return dict(item, status="VERIFIED_RETAINED_REAL_STRUCTURE_PROJECTION", input_sha256=digest)
    return dict(status="USER_PROVIDED_OR_EDITED_SOURCE_UNVERIFIED", input_sha256=digest, activity_used=False, note="A sample attribution is not transferred to edited bytes automatically")
