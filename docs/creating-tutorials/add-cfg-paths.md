# Create and register config

```text
.
└── STSM3714
    ├── tutorial1.yaml
```
The yaml file with `default` settings exists now. Then add the relative path to
`utils.py`:

```python title="utils.py"
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent

PKG_ROOT = Path(__file__).resolve().parent

cfg_paths = {
    "STSM3714": {
        # The tutorial's name and path. Remains the same for all tutorials
        "tutorial 1": PROJECT_ROOT / "configs" / "STSM3714" / "tutorial1.yaml",
    },
}
```

