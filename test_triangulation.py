import unittest

from model import Model, Polygon
from vectors import Vector3f
from triangulation import triangulate_polygon, TriangulatedModel


class TestTriangulation(unittest.TestCase):

    def test_triangle(self):
        polygon = Polygon()
        polygon.vertex_indices = [0, 1, 2]

        result = triangulate_polygon(polygon)

        self.assertEqual(len(result), 1)
        self.assertEqual(result[0].vertex_indices, [0, 1, 2])

    def test_quadrilateral(self):
        polygon = Polygon()
        polygon.vertex_indices = [0, 1, 2, 3]

        result = triangulate_polygon(polygon)

        self.assertEqual(len(result), 2)
        self.assertEqual(result[0].vertex_indices, [0, 1, 2])
        self.assertEqual(result[1].vertex_indices, [0, 2, 3])

    def test_pentagon(self):
        polygon = Polygon()
        polygon.vertex_indices = [4, 7, 2, 9, 5]

        result = triangulate_polygon(polygon)

        self.assertEqual(len(result), 3)
        self.assertEqual(result[0].vertex_indices, [4, 7, 2])
        self.assertEqual(result[1].vertex_indices, [4, 2, 9])
        self.assertEqual(result[2].vertex_indices, [4, 9, 5])

    def test_texture_and_normal_indices(self):
        polygon = Polygon()
        polygon.vertex_indices = [0, 1, 2, 3]
        polygon.texture_vertex_indices = [4, 5, 6, 7]
        polygon.normal_indices = [0, 1, 2, 3]

        result = triangulate_polygon(polygon)

        self.assertEqual(
            result[0].texture_vertex_indices, [4, 5, 6]
        )
        self.assertEqual(
            result[1].texture_vertex_indices, [4, 6, 7]
        )
        self.assertEqual(
            result[0].normal_indices, [0, 1, 2]
        )
        self.assertEqual(
            result[1].normal_indices, [0, 2, 3]
        )

    def test_without_optional_indices(self):
        polygon = Polygon()
        polygon.vertex_indices = [0, 1, 2, 3]

        result = triangulate_polygon(polygon)

        for triangle in result:
            self.assertEqual(triangle.texture_vertex_indices, [])
            self.assertEqual(triangle.normal_indices, [])

    def test_invalid_polygon(self):
        polygon = Polygon()
        polygon.vertex_indices = [0, 1]

        with self.assertRaises(ValueError):
            triangulate_polygon(polygon)

    def test_empty_model(self):
        model = Model()

        result = TriangulatedModel(model)

        self.assertEqual(result.vertices, [])
        self.assertEqual(result.polygons, [])

    def test_model_triangulation(self):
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

        self.assertIsInstance(result, Model)
        self.assertEqual(len(result.vertices), 4)
        self.assertEqual(len(result.polygons), 2)
        self.assertEqual(result.vertices, model.vertices)
        self.assertIsNot(result.vertices, model.vertices)

        self.assertEqual(len(model.polygons), 1)
        self.assertEqual(
            model.polygons[0].vertex_indices, [0, 1, 2, 3]
        )


if __name__ == "__main__":
    unittest.main()