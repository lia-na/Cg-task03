from obj_reader import ObjReader
from obj_writer import ObjWriter
from triangulation import TriangulatedModel


def main():
    model = ObjReader.read("cube.obj")

    result = TriangulatedModel(model)

    ObjWriter.write(result, "result.obj")

    print("Vertices before:", len(model.vertices))
    print("Vertices after:", len(result.vertices))

    print("Polygons before:", len(model.polygons))
    print("Polygons after:", len(result.polygons))

    print("Saved to result.obj")


if __name__ == "__main__":
    main()