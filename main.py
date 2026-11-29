from model import Model, Polygon
from triangulation import TriangulatedModel
from vectors import Vector3f

model = Model()

model.vertices = [
    Vector3f(0, 0, 0),
    Vector3f(1, 0, 0),
    Vector3f(1, 1, 0),
    Vector3f(0, 1, 0)
]

polygon = Polygon()
polygon.vertex_indices = [0, 1, 2, 3]

model.polygons.append(polygon)

result = TriangulatedModel(model)

print("Before:", len(model.polygons))
print("After:", len(result.polygons))

for triangle in result.polygons:
    print(triangle.vertex_indices)