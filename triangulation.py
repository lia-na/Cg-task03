from model import Model, Polygon


def triangulate_polygon(polygon):
    n = len(polygon.vertex_indices)

    if n < 3:
        raise ValueError("Polygon must have at least 3 vertices")

    triangles = []

    for i in range(1, n - 1):
        triangle = Polygon()

        triangle.vertex_indices = [
            polygon.vertex_indices[0],
            polygon.vertex_indices[i],
            polygon.vertex_indices[i + 1]
        ]

        if polygon.texture_vertex_indices:
            triangle.texture_vertex_indices = [
                polygon.texture_vertex_indices[0],
                polygon.texture_vertex_indices[i],
                polygon.texture_vertex_indices[i + 1]
            ]

        if polygon.normal_indices:
            triangle.normal_indices = [
                polygon.normal_indices[0],
                polygon.normal_indices[i],
                polygon.normal_indices[i + 1]
            ]

        triangles.append(triangle)

    return triangles


class TriangulatedModel(Model):
    def __init__(self, model):
        super().__init__()

        self.vertices = model.vertices.copy()
        self.texture_vertices = model.texture_vertices.copy()
        self.normals = model.normals.copy()

        for polygon in model.polygons:
            triangles = triangulate_polygon(polygon)
            self.polygons.extend(triangles)
