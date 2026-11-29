from model import Model, Polygon
from vectors import Vector2f, Vector3f


class ObjReader:
    @staticmethod
    def read(filename):
        model = Model()

        with open(filename, "r", encoding="utf-8") as file:
            for line in file:
                parts = line.split("#", 1)[0].split()

                if not parts:
                    continue

                if parts[0] == "v":
                    model.vertices.append(
                        Vector3f(*map(float, parts[1:4]))
                    )

                elif parts[0] == "vt":
                    model.texture_vertices.append(
                        Vector2f(*map(float, parts[1:3]))
                    )

                elif parts[0] == "vn":
                    model.normals.append(
                        Vector3f(*map(float, parts[1:4]))
                    )

                elif parts[0] == "f":
                    polygon = Polygon()

                    for part in parts[1:]:
                        indices = part.split("/")

                        polygon.vertex_indices.append(
                            int(indices[0]) - 1
                        )

                        if len(indices) > 1 and indices[1]:
                            polygon.texture_vertex_indices.append(
                                int(indices[1]) - 1
                            )

                        if len(indices) > 2 and indices[2]:
                            polygon.normal_indices.append(
                                int(indices[2]) - 1
                            )

                    model.polygons.append(polygon)

        return model