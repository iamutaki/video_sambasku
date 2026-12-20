"""Material toon 2 nada + outline inverted hull untuk presenter 3D."""
import bpy

from palette import lin, OUTLINE

TOON_THRESHOLD = 0.08  # nilai terang (setelah lampu) yang memisahkan nada bayangan dan terang


def toon(name, base, shadow, threshold=TOON_THRESHOLD):
    """Diffuse -> Shader to RGB -> ColorRamp konstan -> Emission, jadi warna akhir persis palet."""
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    diff = nt.nodes.new("ShaderNodeBsdfDiffuse")
    diff.inputs["Color"].default_value = (1, 1, 1, 1)
    s2rgb = nt.nodes.new("ShaderNodeShaderToRGB")
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.interpolation = "CONSTANT"
    e0, e1 = ramp.color_ramp.elements
    e0.position, e0.color = 0.0, lin(shadow)
    e1.position, e1.color = threshold, lin(base)
    emit = nt.nodes.new("ShaderNodeEmission")
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    nt.links.new(diff.outputs["BSDF"], s2rgb.inputs["Shader"])
    nt.links.new(s2rgb.outputs["Color"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], emit.inputs["Color"])
    nt.links.new(emit.outputs["Emission"], out.inputs["Surface"])
    return mat


def flat(name, rgb):
    """Warna rata tanpa bayangan (mata sementara, garis)."""
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    emit = nt.nodes.new("ShaderNodeEmission")
    emit.inputs["Color"].default_value = lin(rgb)
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    nt.links.new(emit.outputs["Emission"], out.inputs["Surface"])
    return mat


def outline_material():
    mat = bpy.data.materials.get("M_Outline")
    if mat is None:
        mat = flat("M_Outline", OUTLINE)
        mat.use_backface_culling = True
    return mat


def add_outline(obj, thickness=0.012):
    """Inverted hull: cangkang luar dengan normal terbalik, sisi depannya dibuang backface culling."""
    mat = outline_material()
    obj.data.materials.append(mat)
    mod = obj.modifiers.new("Outline", "SOLIDIFY")
    mod.thickness = thickness
    mod.offset = 1.0
    mod.use_flip_normals = True
    mod.use_rim = False
    mod.material_offset = len(obj.data.materials) - 1
    return mod
