"""Draw a closed plate outline in the active Rhino document."""
import rhinoscriptsyntax as rs

POINTS = [(0, 0), (80, 0), (80, 20), (70, 30), (0, 30)]


def main():
    vertices = [(x, y, 0) for x, y in POINTS]
    curve_id = rs.AddPolyline(vertices + vertices[:1])
    if curve_id:
        rs.SelectObject(curve_id)


if __name__ == "__main__":
    main()
