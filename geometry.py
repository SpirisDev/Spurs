"""Geometry calculations and coordinate utilities."""
import math
from spurs.constants import MathConstants as mc


class Shapes:
    def area(self, type, *args):
        if type == "square": return args[0] ** 2
        if type in ("rect", "parallelogram"): return args[0] * args[1]
        if type == "triangle": return 0.5 * args[0] * args[1]
        if type == "circle": return mc.pi * args[0] ** 2
        if type == "trapezoid": return 0.5 * (args[0] + args[1]) * args[2]
        if type in ("rhombus", "kite"): return 0.5 * args[0] * args[1]
        if type == "ellipse": return mc.pi * args[0] * args[1]
        if type == "reg_pentagon": return 0.25 * math.sqrt(5 * (5 + 2 * mc.sqrt5) * args[0] ** 2)
        if type == "reg_hexagon": return (3 * mc.sqrt3 / 2) * args[0] ** 2
        if type == "annulus":
            outer, inner = args
            if outer < inner or inner < 0: raise ValueError("radii must satisfy outer >= inner >= 0")
            return mc.pi * (outer ** 2 - inner ** 2)
        raise ValueError(f"Unknown shape: {type}")

    def perimeter(self, type, *args):
        if type == "square": return 4 * args[0]
        if type == "rect": return 2 * (args[0] + args[1])
        if type == "triangle": return sum(args[:3])
        if type == "circle": return 2 * mc.pi * args[0]
        if type == "parallelogram": return 2 * (args[0] + args[1])
        if type == "trapezoid": return sum(args[:4])
        if type == "rhombus": return 4 * args[0]
        if type == "kite": return 2 * (args[0] + args[1])
        if type == "ellipse":
            a, b = args[:2]
            return mc.pi * (3 * (a + b) - math.sqrt((3 * a + b) * (a + 3 * b)))
        if type == "pentagon": return 5 * args[0]
        if type == "hexagon": return 6 * args[0]
        if type == "octagon": return 8 * args[0]
        if type == "annulus": return 2 * mc.pi * (args[0] + args[1])
        raise ValueError(f"Unknown shape: {type}")


class Coordinates:
    def in_quadrant(self, point):
        x, y = point
        if x == 0 or y == 0: return None
        if x > 0: return 1 if y > 0 else 4
        return 2 if y > 0 else 3
    def distance(self, point1, point2):
        x1, y1 = point1
        x2, y2 = point2
        return math.hypot(x2 - x1, y2 - y1)
