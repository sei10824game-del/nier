package com.nier.automata.client;

import com.mojang.blaze3d.vertex.PoseStack;
import com.mojang.blaze3d.vertex.VertexConsumer;
import com.nier.automata.core.NierUnit;
import java.util.ArrayDeque;
import java.util.HashMap;
import java.util.Iterator;
import java.util.Map;
import net.minecraft.client.Minecraft;
import net.minecraft.client.renderer.MultiBufferSource;
import net.minecraft.client.renderer.RenderType;
import net.minecraft.world.phys.Vec3;
import org.joml.Matrix4f;
import org.joml.Vector3f;

/** Light ribbons behind swinging weapons: samples blade base/tip in world space every frame and draws them as an additive strip. */
final class Trails {
    private Trails() {}
    private static final float LIFE = 4.5f;                              // ticks a sample stays visible
    private record Sample(float time, Vec3 a, Vec3 b, float v) {}
    private static final class Mem { final Map<String, ArrayDeque<Sample>> by = new HashMap<>(); }

    static void begin(NierUnit e, float pt) {
        Meshes.trails = null;
        if (e.isInvisible() || e.deathTime > 0) return;
        boolean on = e.isCasting();
        Mem m = e.clientTrail instanceof Mem q ? q : null;
        if (!on) return;
        if (m == null) e.clientTrail = m = new Mem();
        final Mem mem = m; final float now = e.tickCount + pt; final Vec3 cam = Minecraft.getInstance().gameRenderer.getMainCamera().getPosition();
        Meshes.trails = (bone, k, pose) -> {
            Vector3f a = pose.transformPosition(new Vector3f(k[0] / 16f, k[1] / 16f, k[2] / 16f)), b = pose.transformPosition(new Vector3f(k[3] / 16f, k[4] / 16f, k[5] / 16f));
            ArrayDeque<Sample> d = mem.by.computeIfAbsent(bone, x -> new ArrayDeque<>());
            Vec3 wa = cam.add(a.x, a.y, a.z), wb = cam.add(b.x, b.y, b.z); Sample last = d.peekLast();
            if (last != null && (now < last.time || now - last.time > 3)) { d.clear(); last = null; }
            float v = last == null || now - last.time < 1e-3 ? 0 : (float) (wb.distanceTo(last.b) / (now - last.time));
            if (last == null || now - last.time > 0.04f) d.addLast(new Sample(now, wa, wb, last == null ? 0 : v * 0.6f + last.v * 0.4f));
        };
    }

    static void end(NierUnit e, float pt, PoseStack ps, MultiBufferSource buf) {
        Meshes.trails = null;
        if (!(e.clientTrail instanceof Mem m) || m.by.isEmpty()) return;
        float now = e.tickCount + pt; Vec3 cam = Minecraft.getInstance().gameRenderer.getMainCamera().getPosition();
        int rgb = e.trailColor(); float r = ((rgb >> 16) & 255) / 255f, g = ((rgb >> 8) & 255) / 255f, bl = (rgb & 255) / 255f;
        VertexConsumer vc = null; Matrix4f id = new Matrix4f();
        for (Iterator<ArrayDeque<Sample>> it = m.by.values().iterator(); it.hasNext(); ) {
            ArrayDeque<Sample> d = it.next();
            while (!d.isEmpty() && (now - d.peekFirst().time > LIFE || now < d.peekFirst().time)) d.pollFirst();
            if (d.isEmpty()) { it.remove(); continue; }
            Sample p = null;
            for (Sample s : d) {
                if (p != null) {
                    float ka = alpha(p, now), kb = alpha(s, now);
                    if (ka + kb > 0.02f) {
                        if (vc == null) vc = buf.getBuffer(RenderType.lightning());
                        Vec3 pm = p.a.lerp(p.b, 0.55), sm = s.a.lerp(s.b, 0.55);
                        quad(vc, id, cam, pm, p.b, s.b, sm, r, g, bl, 0, ka, kb, 0);                 // coloured body, bright at the tip
                        quad(vc, id, cam, p.a.lerp(p.b, 0.86), p.b, s.b, s.a.lerp(s.b, 0.86), 1, 1, 1, 0, ka * 0.9f, kb * 0.9f, 0);
                    }
                }
                p = s;
            }
        }
    }
    private static float alpha(Sample s, float now) {
        float a = 1 - (now - s.time) / LIFE; return a * a * Math.min(1f, Math.max(0f, (s.v - 0.12f) * 2.2f)) * 0.8f;
    }
    private static void quad(VertexConsumer vc, Matrix4f id, Vec3 cam, Vec3 a, Vec3 b, Vec3 c, Vec3 d, float r, float g, float bl, float aa, float ab, float ac, float ad) {
        v(vc, id, cam, a, r, g, bl, aa); v(vc, id, cam, b, r, g, bl, ab); v(vc, id, cam, c, r, g, bl, ac); v(vc, id, cam, d, r, g, bl, ad);
        v(vc, id, cam, d, r, g, bl, ad); v(vc, id, cam, c, r, g, bl, ac); v(vc, id, cam, b, r, g, bl, ab); v(vc, id, cam, a, r, g, bl, aa);
    }
    private static void v(VertexConsumer vc, Matrix4f id, Vec3 cam, Vec3 p, float r, float g, float b, float a) {
        vc.vertex(id, (float) (p.x - cam.x), (float) (p.y - cam.y), (float) (p.z - cam.z)).color(r, g, b, a).endVertex();
    }
}
