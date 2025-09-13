"""
Cylinder plugin for the Prism Viewer application.
"""

import math
from typing import Any, Dict, List

from plugin_manager.plugin_interface import ShapePlugin


class Cylinder(ShapePlugin):
    """Plugin for cylinder shapes."""

    @property
    def name(self) -> str:
        return "Cylinder"

    @property
    def display_name(self) -> str:
        return "Cylinder"

    @property
    def author(self) -> str:
        return "Sumagna Das"

    @property
    def description(self) -> str:
        return "Cylindrical prism with circular cross-section"

    @property
    def version(self) -> str:
        return "1.0.0"

    def get_parameters(self) -> List[Dict[str, Any]]:
        """Get the parameters required for this shape."""
        return [
            {
                "name": "radius",
                "type": "float",
                "description": "Radius of the cylinder",
                "min_value": 0.1,
                "max_value": 1000.0,
                "unit": "mm",
            },
            {
                "name": "height",
                "type": "float",
                "description": "Height of the cylinder",
                "min_value": 0.1,
                "max_value": 1000.0,
                "unit": "mm",
            },
        ]

    def validate_parameters(self, **parameters) -> bool:
        """Validate the provided parameters."""
        required_params = ["radius", "height"]

        # Check if all required parameters are present
        for param in required_params:
            if param not in parameters:
                return False

        # Check if parameters are positive numbers
        try:
            radius = float(parameters["radius"])
            height = float(parameters["height"])

            if radius <= 0 or height <= 0:
                return False

            return True
        except (ValueError, TypeError):
            return False

    def calculate_volume(self, **parameters) -> float:
        """Calculate the volume of the cylinder."""
        if not self.validate_parameters(**parameters):
            raise ValueError("Invalid parameters for cylinder volume calculation")

        radius = float(parameters["radius"])
        height = float(parameters["height"])

        return math.pi * radius * radius * height

    def calculate_surface_area(self, **parameters) -> float:
        """Calculate the surface area of the cylinder."""
        if not self.validate_parameters(**parameters):
            raise ValueError("Invalid parameters for cylinder surface area calculation")

        radius = float(parameters["radius"])
        height = float(parameters["height"])

        # Surface area = 2πr(r + h)
        return 2 * math.pi * radius * (radius + height)

    def generate_cad_data(self, **parameters) -> Dict[str, Any]:
        """Generate CAD data for the cylinder."""
        if not self.validate_parameters(**parameters):
            raise ValueError("Invalid parameters for cylinder CAD generation")

        radius = float(parameters["radius"])
        height = float(parameters["height"])

        # Generate vertices for a cylinder (simplified as a polygon)
        vertices = []
        faces = []

        # Number of sides for the cylinder approximation
        sides = 32

        # Generate bottom circle vertices
        for i in range(sides):
            angle = 2 * math.pi * i / sides
            x = radius * math.cos(angle)
            y = radius * math.sin(angle)
            vertices.append([x, y, 0])  # Bottom circle

        # Generate top circle vertices
        for i in range(sides):
            angle = 2 * math.pi * i / sides
            x = radius * math.cos(angle)
            y = radius * math.sin(angle)
            vertices.append([x, y, height])  # Top circle

        # Generate faces
        # Bottom face (triangle fan)
        for i in range(sides - 2):
            faces.append([0, i + 1, i + 2])

        # Top face (triangle fan)
        top_center = len(vertices)
        vertices.append([0, 0, height])  # Top center
        for i in range(sides - 2):
            faces.append([top_center, sides + i + 2, sides + i + 1])

        # Side faces (rectangles as triangles)
        for i in range(sides):
            next_i = (i + 1) % sides
            # Two triangles per side face
            faces.append([i, next_i, sides + i])
            faces.append([next_i, sides + next_i, sides + i])

        return {
            "designation": parameters.get("designation", "CYL001"),
            "cad_type": "cylinder",
            "vertices": vertices,
            "faces": faces,
            "dimensions": {"radius": radius, "height": height},
        }
