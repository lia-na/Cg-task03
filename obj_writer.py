class ObjWriter:
    @staticmethod
    def write(model, filename):
        with open(filename, "w", encoding="utf-8") as file:

            for vertex in model.vertices:
                file.write(
                    f"v {vertex.x} {vertex.y} {vertex.z}\n"
                )

            for texture in model.texture_vertices:
                file.write(
                    f"vt {texture.x} {texture.y}\n"
                )

            for normal in model.normals:
                file.write(
                    f"vn {normal.x} {normal.y} {normal.z}\n"
                )

            for polygon in model.polygons:
                parts = []

                for i in range(len(polygon.vertex_indices)):
                    v = polygon.vertex_indices[i] + 1

                    vt = ""
                    vn = ""

                    if polygon.texture_vertex_indices:
                        vt = polygon.texture_vertex_indices[i] + 1

                    if polygon.normal_indices:
                        vn = polygon.normal_indices[i] + 1

                    if vn != "":
                        parts.append(f"{v}/{vt}/{vn}")
                    elif vt != "":
                        parts.append(f"{v}/{vt}")
                    else:
                        parts.append(str(v))

                file.write("f " + " ".join(parts) + "\n")