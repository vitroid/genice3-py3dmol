# genice3-py3dmol

A GenIce3 exporter plugin for interactive 3D visualization using py3Dmol.

## Installation

```bash
pip install genice3-py3dmol
```

## Usage

```python
from genice3.plugin import UnitCell, Exporter
from genice3.genice import GenIce3

# Create a GenIce3 instance
genice = GenIce3(unitcell=UnitCell("ice1h_unit"))

# Get py3Dmol view
Exporter("py3dmol").get_view(genice).show()
```

## Requirements

- Python >= 3.9
- genice3 >= 3.0
- py3Dmol >= 2.0.4

## License

MIT
