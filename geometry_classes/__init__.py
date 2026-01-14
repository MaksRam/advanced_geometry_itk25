# Impordime vajalikud geomeetrilise kujundi klassid
# NOTE Kujundi klassi failinimi muuda väiksetähega
from .cube import Cube
from .cuboid import Cuboid
from .cylinder import Cylinder
from .cylinder import Rectangle


# Paneme kõik geomeetrilised kujundid listi nimega SHAPES
SHAPES = [Cube, Cuboid, Cylinder, Rectangle]
