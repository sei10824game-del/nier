package com.nier.automata.client;

import net.minecraft.client.renderer.texture.OverlayTexture;
import com.mojang.blaze3d.vertex.PoseStack;
import com.mojang.blaze3d.vertex.VertexConsumer;
import com.nier.automata.NierAutomata;
import java.io.BufferedInputStream;
import java.io.DataInputStream;
import java.io.IOException;
import java.util.ArrayList;
import java.util.EnumSet;
import java.util.HashMap;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.WeakHashMap;
import net.minecraft.client.Minecraft;
import net.minecraft.client.model.geom.ModelLayerLocation;
import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.client.renderer.entity.EntityRendererProvider;
import net.minecraft.core.Direction;
import net.minecraft.resources.ResourceLocation;
import org.joml.Matrix3f;
import org.joml.Matrix4f;

/**
 * Loads the smooth meshes written by tools/mesh (assets/nierautomata/meshes/ID.nmsh) into ordinary {@link ModelPart} trees, so every
 * model class, bone name and AnimClip keeps working. Each bone holds one cube that emits arbitrary quads, at two levels of detail.
 */
public final class Meshes {
    private Meshes() {}

    /** Bone tree plus lookup tables. extra = physics (6 floats) or weapon trail (7 floats) parameters per bone. */
    public record Rig(ModelPart root, Map<String, ModelPart> bones, Map<String, String> parents, Map<String, float[]> extra) {}
    private static final Map<ModelPart, Rig> RIGS = new WeakHashMap<>();
    /** Render state read by the cubes: level of detail (0 near, 1 far) and whether only emissive quads are drawn. */
    static int lod = 0;
    static boolean glowPass = false;
    /** Hologram outline: vertices are whitened (vanilla overlay texture) the more edge-on the surface is to the camera. */
    public static boolean rim = false;
    /** Receives the pose of every trail bone while the normal pass is drawn; null = off. */
    static TrailSink trails;
    interface TrailSink { void accept(String bone, float[] marker, Matrix4f pose); }

    public static Rig of(ModelPart root) { return RIGS.get(root); }

    /** Draws a loose mesh (companion, prop) with its texture and glow map; the pose stack is in model space. */
    public static void draw(ModelPart root, ResourceLocation tex, PoseStack ps, net.minecraft.client.renderer.MultiBufferSource buf, int light) {
        int no = net.minecraft.client.renderer.texture.OverlayTexture.NO_OVERLAY;
        root.render(ps, buf.getBuffer(net.minecraft.client.renderer.RenderType.entityCutoutNoCull(tex)), light, no); glowPass = true;
        try { root.render(ps, buf.getBuffer(net.minecraft.client.renderer.RenderType.eyes(new ResourceLocation(tex.getNamespace(), tex.getPath().replace(".png", "_glow.png")))), 0xF000F0, no); } finally { glowPass = false; }
    }
    public static boolean exists(String id) { return Minecraft.getInstance().getResourceManager().getResource(file(id)).isPresent(); }
    private static ResourceLocation file(String id) { return new ResourceLocation(NierAutomata.MODID, "meshes/" + id + ".nmsh"); }

    /** The unit's mesh; an empty model (plus a log line) when the file is missing, so a broken pack never crashes the game. */
    public static ModelPart bake(String id) {
        ModelPart p = load(id);
        if (p == null) { com.mojang.logging.LogUtils.getLogger().error("NieR: missing mesh {}", id); p = new ModelPart(List.of(), Map.of()); }
        return p;
    }

    public static ModelPart load(String id) {
        var res = Minecraft.getInstance().getResourceManager().getResource(file(id));
        if (res.isEmpty()) return null;
        try (DataInputStream in = new DataInputStream(new BufferedInputStream(res.get().open(), 1 << 16))) {
            if (in.readInt() != 0x4e4d5331) throw new IOException("bad magic");
            int n = in.readUnsignedShort();
            List<ModelPart> parts = new ArrayList<>(); List<Map<String, ModelPart>> kids = new ArrayList<>(); List<String> names = new ArrayList<>();
            Map<String, ModelPart> top = new LinkedHashMap<>(), bones = new HashMap<>();
            Map<String, String> parents = new HashMap<>(); Map<String, float[]> extra = new HashMap<>();
            for (int i = 0; i < n; i++) {
                String name = in.readUTF(); int parent = in.readShort();
                float[] p = new float[6]; for (int k = 0; k < 6; k++) p[k] = in.readFloat();
                float[] ex = new float[in.readUnsignedByte()]; for (int k = 0; k < ex.length; k++) ex[k] = in.readFloat();
                Lod[] lods = {Lod.read(in), Lod.read(in)};
                Map<String, ModelPart> ch = new LinkedHashMap<>();
                ModelPart mp = new ModelPart(lods[0].quads.length == 0 ? List.of() : List.of(new MeshCube(name, lods, ex.length == 7 ? ex : null)), ch);
                mp.setPos(p[0], p[1], p[2]); mp.setRotation(p[3], p[4], p[5]); mp.setInitialPose(mp.storePose());
                parts.add(mp); kids.add(ch); names.add(name); bones.put(name, mp);
                if (ex.length > 0) extra.put(name, ex);
                if (parent < 0) top.put(name, mp); else { kids.get(parent).put(name, mp); parents.put(name, names.get(parent)); }
            }
            ModelPart root = new ModelPart(List.of(), top);
            RIGS.put(root, new Rig(root, bones, parents, extra));
            return root;
        } catch (IOException e) { throw new IllegalStateException("nierautomata mesh " + id, e); }
    }

    /** Indexed vertices (x,y,z,nx,ny,nz,u,v) of one bone; quads from glowStart on touch emissive texels. */
    private record Lod(float[] v, short[] quads, int glowStart) {
        static Lod read(DataInputStream in) throws IOException {
            int nv = in.readUnsignedShort(), nq = in.readUnsignedShort(), ng = in.readUnsignedShort();
            float[] v = new float[nv * 8]; short[] q = new short[nq * 4];
            for (int i = 0; i < nv; i++) for (int k = 0; k < 3; k++) v[i * 8 + k] = in.readShort() / 4096f;      // 1/256 px, 16 px per block
            for (int i = 0; i < nv; i++) for (int k = 3; k < 6; k++) v[i * 8 + k] = in.readByte() / 127f;
            for (int i = 0; i < nv; i++) for (int k = 6; k < 8; k++) v[i * 8 + k] = in.readUnsignedShort() / 65535f;
            for (int i = 0; i < q.length; i++) q[i] = in.readShort();
            return new Lod(v, q, ng * 4);
        }
    }

    private static final class MeshCube extends ModelPart.Cube {
        private static float[] scratch = new float[4096];
        private final String name; private final Lod[] lods; private final float[] trail;
        MeshCube(String name, Lod[] lods, float[] trail) {
            super(0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, false, 64, 64, EnumSet.noneOf(Direction.class));
            this.name = name; this.lods = lods; this.trail = trail;
        }
        @Override public void compile(PoseStack.Pose pose, VertexConsumer vc, int light, int overlay, float r, float g, float b, float a) {
            Matrix4f m = pose.pose(); Matrix3f n = pose.normal();
            if (trail != null && trails != null && !glowPass) trails.accept(name, trail, m);
            Lod l = lods[lod]; float[] v = l.v; short[] q = l.quads;
            int from = glowPass ? l.glowStart : 0;
            if (from >= q.length) return;
            int nv = v.length / 8;
            if (scratch.length < nv * 6) scratch = new float[nv * 6 + 1024];
            float[] s = scratch;
            float a00 = m.m00(), a10 = m.m10(), a20 = m.m20(), a30 = m.m30(), a01 = m.m01(), a11 = m.m11(), a21 = m.m21(), a31 = m.m31(), a02 = m.m02(), a12 = m.m12(), a22 = m.m22(), a32 = m.m32();
            float b00 = n.m00(), b10 = n.m10(), b20 = n.m20(), b01 = n.m01(), b11 = n.m11(), b21 = n.m21(), b02 = n.m02(), b12 = n.m12(), b22 = n.m22();
            for (int i = 0, k = 0, o = 0; i < nv; i++, k += 8, o += 6) {
                float x = v[k], y = v[k + 1], z = v[k + 2], nx = v[k + 3], ny = v[k + 4], nz = v[k + 5];
                s[o] = a00 * x + a10 * y + a20 * z + a30; s[o + 1] = a01 * x + a11 * y + a21 * z + a31; s[o + 2] = a02 * x + a12 * y + a22 * z + a32;
                s[o + 3] = b00 * nx + b10 * ny + b20 * nz; s[o + 4] = b01 * nx + b11 * ny + b21 * nz; s[o + 5] = b02 * nx + b12 * ny + b22 * nz;
            }
            for (int i = from; i < q.length; i++) {
                int k = q[i], o = k * 6, u = k * 8 + 6; if (rim) { float f = 1 - Math.abs(s[o + 5]); overlay = OverlayTexture.pack((int) (15.9f * f * f), 10); }
                vc.vertex(s[o], s[o + 1], s[o + 2], r, g, b, a, v[u], v[u + 1], overlay, light, s[o + 3], s[o + 4], s[o + 5]);
            }
        }
    }
}
