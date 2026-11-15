"""Only installed known validator implementations may inspect a saved bundle."""
import json
from pathlib import Path
from . import workflow,product_workflow

def inspect_bundle(folder,expected_manifest_sha256,expected_bundle_sha256=None):
    folder=Path(folder)
    if workflow.sha(folder/'manifest.json')!=expected_manifest_sha256:
        raise ValueError('Stored manifest identity changed')
    manifest=json.loads((folder/'manifest.json').read_text(encoding='utf-8'))
    version=manifest.get('toolchain',{}).get('workflow_source_sha256')
    for module in [workflow,product_workflow]:
        if version==workflow.sha(Path(module.__file__)):
            return module.inspect_bundle(folder,expected_manifest_sha256,expected_bundle_sha256)
    raise ValueError('Saved artifact uses a validator version not installed here; preserved archive requires its exact version')
