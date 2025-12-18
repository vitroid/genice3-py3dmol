# coding: utf-8
"""
GenIce3 exporter plugin to visualize structures with py3Dmol.

Usage:
    from genice3.plugin import UnitCell, Exporter
    from genice3.genice import GenIce3

    genice = GenIce3(unitcell=UnitCell("ice1h_unit"))
    view = Exporter("py3dmol").show(genice)
    view.show()

Options:
    (Currently no options are supported)
"""

import py3Dmol
from genice3.plugin import Exporter
import sys
from io import TextIOWrapper
from genice3.genice import GenIce3

desc = {
    "ref": {},
    "brief": "py3Dmol interactive 3D visualization.",
    "usage": __doc__,
}


def get_view(genice: GenIce3, **kwargs):
    """
    Generate a py3Dmol view object for interactive 3D visualization.

    Args:
        genice: GenIce3 instance
        **kwargs: Additional options (currently unused)

    Returns:
        py3Dmol view object
    """
    gro = Exporter("gromacs").dumps(genice, **kwargs)
    view = py3Dmol.view()
    view.addModel(gro, "gro")
    view.setStyle(
        {
            "stick": {},
        }
    )
    view.addUnitCell()
    view.zoomTo()
    return view


def dump(genice: GenIce3, file: TextIOWrapper = sys.stdout, **options):
    """
    Dump function (not implemented).

    py3Dmol is primarily for interactive visualization, so file output
    is not supported.
    """
    raise NotImplementedError("dump is not implemented for py3dmol exporter")
