package com.nier.automata.client;

import com.mojang.blaze3d.vertex.DefaultVertexFormat;
import com.mojang.blaze3d.vertex.PoseStack;
import com.mojang.blaze3d.vertex.VertexConsumer;
import com.mojang.blaze3d.vertex.VertexFormat;
import com.nier.automata.NierAutomata;
import com.nier.automata.core.Fx;
import com.nier.automata.core.Net;
import java.util.ArrayList;
import java.util.Iterator;
import java.util.List;
import net.minecraft.client.Minecraft;
import net.minecraft.client.renderer.GameRenderer;
import net.minecraft.client.renderer.MultiBufferSource;
import net.minecraft.client.renderer.RenderStateShard;
import net.minecraft.client.renderer.RenderType;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.util.Mth;
import net.minecraft.world.phys.Vec3;
import net.minecraftforge.client.event.RenderLevelStageEvent;
import net.minecraftforge.client.event.ViewportEvent;
import org.joml.Matrix4f;

/** Draws the big combat effects (crescent slashes, beams, shockwaves, flashes, light pillars) as additive textured geometry, plus a light camera shake. */
public final class Vfx {
    private Vfx() {}
    private static final int MAX = 256;
    private record Live(Net.Effect e, float start, float life, int seed) {}
    private static final List<Live> LIVE = new ArrayList<>();
    private static float shake;

    /** Shader state access. */
    static final class Type extends RenderStateShard {
        private Type() { super("", () -> {}, () -> {}); }
        static RenderType add(String tex) {
            return RenderType.create("nier_add_" + tex, DefaultVertexFormat.POSITION_COLOR_TEX, VertexFormat.Mode.QUADS, 4096, false, false, RenderType.CompositeState.builder()
                    .setShaderState(new ShaderStateShard(() -> GlowParticle.soft)).setTextureState(new TextureStateShard(new ResourceLocation(NierAutomata.MODID, "textures/vfx/" + tex + ".png"), true, false))
                    .setTransparencyState(LIGHTNING_TRANSPARENCY).setCullState(NO_CULL).setWriteMaskState(COLOR_WRITE).createCompositeState(false));
        }
    }
    static final RenderType FLARE = Type.add("flare"), BEAM = Type.add("beam"), SLASH = Type.add("slash"), RING = Type.add("ring"), STAR = Type.add("star");

    private static float now() { Minecraft mc = Minecraft.getInstance(); return mc.level == null ? 0 : (mc.level.getGameTime() % 1000000L) + mc.getFrameTime(); }

    public static void add(Net.Effect e) {
        Minecraft mc = Minecraft.getInstance(); if (mc.level == null) return;
        float life = switch (e.type()) { case Fx.V_SLASH -> 7f; case Fx.V_BEAM -> 2.6f; case Fx.V_SHOCK -> 9f; case Fx.V_BURST -> 7f; case Fx.V_PILLAR -> 8f; default -> 5f; };
        if (LIVE.size() >= MAX) LIVE.remove(0);
        LIVE.add(new Live(e, now(), life, mc.level.random.nextInt(1000)));
        if (mc.player != null) {
            double d = Math.sqrt(mc.player.distanceToSqr(e.x(), e.y(), e.z())), mag = switch (e.type()) { case Fx.V_SHOCK -> e.f()[0] * 0.28; case Fx.V_BURST -> e.f()[0] * 0.035; default -> 0; };
            if (mag > 0.35) shake = Math.min(1.6f, Math.max(shake, (float) (mag * Mth.clamp(1.2 - d / 22, 0, 1))));
        }
    }

    public static void onCamera(ViewportEvent.ComputeCameraAngles e) {
        if (shake < 0.02f) return;
        float t = now() * 2.1f, k = shake * Minecraft.getInstance().options.screenEffectScale().get().floatValue();
        e.setPitch(e.getPitch() + Mth.sin(t * 1.3f) * k * 0.7f); e.setYaw(e.getYaw() + Mth.sin(t * 1.7f + 2) * k * 0.5f); e.setRoll(e.getRoll() + Mth.sin(t + 1) * k * 0.6f);
    }
    public static void onTick(net.minecraftforge.event.TickEvent.ClientTickEvent e) {
        if (e.phase != net.minecraftforge.event.TickEvent.Phase.END) return;
        shake *= 0.82f; if (Minecraft.getInstance().level == null) LIVE.clear();
    }

    public static void onRender(RenderLevelStageEvent ev) {
        if (ev.getStage() != RenderLevelStageEvent.Stage.AFTER_PARTICLES || LIVE.isEmpty()) return;
        MultiBufferSource.BufferSource buf = Minecraft.getInstance().renderBuffers().bufferSource();
        Vec3 cam = ev.getCamera().getPosition(); float t = now(); PoseStack ps = ev.getPoseStack(); Matrix4f m = ps.last().pose();
        for (Iterator<Live> it = LIVE.iterator(); it.hasNext(); ) {
            Live l = it.next(); float k = (t - l.start) / l.life;
            if (k >= 1 || k < -0.5f) { it.remove(); continue; }
            Vec3 at = new Vec3(l.e.x(), l.e.y(), l.e.z()); float[] f = l.e.f(); k = Math.max(0, k);
            boolean flash = l.e.type() == Fx.V_BURST || l.e.type() == Fx.V_FLASH;                    // a blast on the viewer must not white out the screen
            Draw d = new Draw(buf, m, cam, l.e.rgb(), flash ? Mth.clamp((float) at.distanceTo(cam) / 4f - 0.25f, 0.05f, 1) : 1);
            switch (l.e.type()) {
                case Fx.V_SLASH -> slash(d, at, f, k, l.seed);
                case Fx.V_BEAM -> beam(d, at, new Vec3(f[0], f[1], f[2]), f[3], k, t);
                case Fx.V_SHOCK -> shock(d, at, f[0], k);
                case Fx.V_BURST -> burst(d, at, f[0], k, l.seed);
                case Fx.V_PILLAR -> pillar(d, at, f[0], f[1], k, t);
                default -> d.board(FLARE, at, f.length > 0 ? f[0] : 1, 0, 1 - k, false);
            }
        }
        for (RenderType r : new RenderType[]{BEAM, SLASH, RING, STAR, FLARE}) buf.endBatch(r);
    }

    private static float out(float x) { x = 1 - Mth.clamp(x, 0, 1); return 1 - x * x * x; }

    /** The leading edge races along the arc, then the tail catches up while the band thins toward the rim. */
    private static void slash(Draw d, Vec3 c, float[] f, float k, int seed) {
        double yaw = Math.toRadians(f[0]), tilt = Math.toRadians(f[1]); float arc = f[2] * Mth.DEG_TO_RAD, R = f[3], dir = f[4];
        Vec3 fwd = new Vec3(-Math.sin(yaw), 0, Math.cos(yaw)), side = new Vec3(Math.cos(yaw), 0, Math.sin(yaw)), roll = new Vec3(side.x * Math.cos(tilt), Math.sin(tilt), side.z * Math.cos(tilt));
        float head = out(k / 0.42f), tail = out((k - 0.22f) / 0.85f) * 0.92f, fade = 1 - Mth.clamp((k - 0.45f) / 0.55f, 0, 1); int n = 48;
        for (int pass = 0; pass < 2; pass++) {
            float inner = pass == 0 ? R * (0.42f + 0.34f * k) : R * 0.90f, a = pass == 0 ? 0.85f * fade : fade; VertexConsumer vc = d.buf.getBuffer(SLASH);
            Vec3 pi = null, po = null; float pu = 0;
            for (int i = 0; i <= n; i++) {
                float u = tail + (head - tail) * i / n, ang = (u - 0.5f) * arc * dir, tip = (float) Math.sin(Math.PI * Math.pow((double) i / n, 0.8));
                float in = Mth.lerp((float) Math.sqrt(Math.max(0, tip)), R * 0.97f, inner); Vec3 w = fwd.scale(Math.cos(ang)).add(roll.scale(Math.sin(ang)));
                Vec3 a0 = c.add(w.scale(in)), b0 = c.add(w.scale(R)); float uu = (float) i / n;
                if (pi != null) { int col = pass == 0 ? d.rgb : 0xffffff;
                    d.v(vc, pi, pu, 1, col, a); d.v(vc, po, pu, 0, col, a); d.v(vc, b0, uu, 0, col, a); d.v(vc, a0, uu, 1, col, a); }
                pi = a0; po = b0; pu = uu;
            }
        }
    }

    private static void beam(Draw d, Vec3 a, Vec3 v, float r, float k, float t) {
        float fade = 1 - k * k; double len = v.length(); Vec3 b = a.add(v), dir = v.scale(1 / len), mid = a.add(v.scale(0.5)).subtract(d.cam);
        float w = Math.max(0.12f, r) * (1.05f + 0.15f * Mth.sin(t * 3.1f)) * (1 - 0.45f * k);
        Vec3 side = side(d, a, dir); float s = -t * 0.35f, tile = (float) (len / 6);
        d.strip(BEAM, a, b, side.scale(w * 3.4), s, s + tile, d.rgb, 0.34f * fade); d.strip(BEAM, a, b, side.scale(w * 1.6), s * 2, s * 2 + tile, d.rgb, 0.75f * fade); d.strip(BEAM, a, b, side.scale(w * 0.7), s * 3, s * 3 + tile, 0xffffff, 0.8f * fade);
        Vec3 u = dir.cross(Math.abs(dir.y) > 0.9 ? new Vec3(1, 0, 0) : new Vec3(0, 1, 0)).normalize(), q = dir.cross(u); int n = Mth.clamp((int) (len * 5), 12, 160);
        for (int h = 0; h < 2; h++) {
            Vec3 p = null;
            for (int i = 0; i <= n; i++) {
                double x = (double) i / n, an = x * len * 1.5 - t * 1.1 + h * Math.PI; Vec3 c = a.add(v.scale(x)).add(u.scale(Math.cos(an) * w * 1.25)).add(q.scale(Math.sin(an) * w * 1.25));
                if (p != null) d.strip(BEAM, p, c, side.scale(w * 0.22), 0, 1, d.rgb, 0.9f * fade); p = c;
            }
        }
        d.board(FLARE, a, w * 5.5f, 0, fade, false); d.board(STAR, a, w * 7f, t * 0.12f, fade * 0.8f, true); d.board(FLARE, b, w * 6f, 0, fade, false); d.board(STAR, b, w * 8f, -t * 0.2f, fade, true);
    }
    private static Vec3 side(Draw d, Vec3 a, Vec3 dir) {
        Vec3 to = a.subtract(d.cam); to = to.subtract(dir.scale(to.dot(dir))); Vec3 s = dir.cross(to); return s.lengthSqr() < 1e-6 ? new Vec3(0, 1, 0) : s.normalize();
    }

    private static void shock(Draw d, Vec3 c, float R, float k) {
        float r = R * (0.72f + 0.55f * out(k)), fade = (1 - k) * (1 - k), h = Math.min(1.6f, 0.25f + R * 0.16f) * (1 - k * 0.6f); Vec3 g = c.add(0, 0.07, 0);
        VertexConsumer vc = d.buf.getBuffer(RING); float q = r * 1.12f;
        d.v(vc, g.add(-q, 0, -q), 0, 0, d.rgb, fade); d.v(vc, g.add(-q, 0, q), 0, 1, d.rgb, fade); d.v(vc, g.add(q, 0, q), 1, 1, d.rgb, fade); d.v(vc, g.add(q, 0, -q), 1, 0, d.rgb, fade);
        vc = d.buf.getBuffer(SLASH); int n = 36;                                 // low wall of light standing on the ring
        for (int i = 0; i < n; i++) {
            double a0 = i * Math.PI * 2 / n, a1 = (i + 1) * Math.PI * 2 / n; Vec3 p0 = g.add(Math.cos(a0) * r, 0, Math.sin(a0) * r), p1 = g.add(Math.cos(a1) * r, 0, Math.sin(a1) * r); float hh = h * (0.75f + 0.25f * Mth.sin(i * 2.7f));
            d.v(vc, p0, 0.5f, 0.05f, d.rgb, fade); d.v(vc, p1, 0.5f, 0.05f, d.rgb, fade); d.v(vc, p1.add(0, hh, 0), 0.5f, 1, d.rgb, 0); d.v(vc, p0.add(0, hh, 0), 0.5f, 1, d.rgb, 0);
        }
    }

    private static void burst(Draw d, Vec3 c, float n, float k, int seed) {
        float s = 0.5f + Mth.clamp(n, 2, 60) * 0.055f, fade = (1 - k) * (1 - k);
        d.board(FLARE, c, s * (1.2f + 1.3f * out(k * 1.5f)), 0, fade, false); d.board(FLARE, c, s * 0.8f * (1 - k), 0, fade, true); d.board(STAR, c, s * (1.6f + out(k) * 1.2f), seed, fade, true); d.board(RING, c, s * (0.4f + 1.5f * out(k)), 0, fade * 0.8f, false);
    }

    private static void pillar(Draw d, Vec3 b, float h, float r, float k, float t) {
        float fade = (1 - k) * Math.min(1, k * 6), hh = h * out(k * 3); Vec3 top = b.add(0, hh, 0), side = side(d, b, new Vec3(0, 1, 0)); r = Math.max(0.2f, r) * (1 - 0.5f * k);
        d.strip(BEAM, b, top, side.scale(r * 2.6), -t * 0.2f, -t * 0.2f + h / 5, d.rgb, 0.6f * fade); d.strip(BEAM, b, top, side.scale(r * 1.1), -t * 0.5f, -t * 0.5f + h / 5, 0xffffff, 0.9f * fade);
        VertexConsumer vc = d.buf.getBuffer(RING); float q = r * 3.2f; Vec3 g = b.add(0, 0.08, 0);
        d.v(vc, g.add(-q, 0, -q), 0, 0, d.rgb, fade); d.v(vc, g.add(-q, 0, q), 0, 1, d.rgb, fade); d.v(vc, g.add(q, 0, q), 1, 1, d.rgb, fade); d.v(vc, g.add(q, 0, -q), 1, 0, d.rgb, fade);
        d.board(FLARE, b, r * 5, 0, fade, false);
    }

    /** Vertex helpers in camera-relative space. */
    record Draw(MultiBufferSource buf, Matrix4f m, Vec3 cam, int rgb, float fade) {
        void v(VertexConsumer vc, Vec3 p, float u, float v, int c, float a) {
            float near = Mth.clamp((float) p.distanceTo(cam) / 2.4f - 0.3f, 0.06f, 1) * fade;      // never white out the player's own view
            vc.vertex(m, (float) (p.x - cam.x), (float) (p.y - cam.y), (float) (p.z - cam.z)).color((c >> 16 & 255) / 255f, (c >> 8 & 255) / 255f, (c & 255) / 255f, Mth.clamp(a, 0, 1) * near).uv(u, v).endVertex();
        }
        void strip(RenderType t, Vec3 a, Vec3 b, Vec3 w, float v0, float v1, int c, float al) {
            VertexConsumer vc = buf.getBuffer(t); v(vc, a.subtract(w), 0, v0, c, al); v(vc, a.add(w), 1, v0, c, al); v(vc, b.add(w), 1, v1, c, al); v(vc, b.subtract(w), 0, v1, c, al);
        }
        /** Camera-facing quad with half size s. */
        void board(RenderType t, Vec3 p, float s, float roll, float al, boolean white) {
            var q = Minecraft.getInstance().gameRenderer.getMainCamera().rotation(); VertexConsumer vc = buf.getBuffer(t); int c = white ? 0xffffff : rgb; float cs = Mth.cos(roll) * s, sn = Mth.sin(roll) * s;
            float[][] k = {{-1, -1}, {1, -1}, {1, 1}, {-1, 1}};
            Vec3 to = cam.subtract(p); double far = to.length(), pull = Math.min(s * 0.8, far * 0.5) / Math.max(far, 1e-3);      // nearer and smaller = same picture, but the ground no longer cuts it in half
            p = p.add(to.scale(pull)); cs *= 1 - pull; sn *= 1 - pull;
            for (float[] e : k) { var o = q.transform(new org.joml.Vector3f(e[0] * cs - e[1] * sn, e[0] * sn + e[1] * cs, 0)); v(vc, p.add(o.x, o.y, o.z), e[0] * .5f + .5f, e[1] * .5f + .5f, c, al); }
        }
    }
}
