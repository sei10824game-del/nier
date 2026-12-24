package com.nier.automata.client;

import com.mojang.blaze3d.systems.RenderSystem;
import com.mojang.blaze3d.vertex.BufferBuilder;
import com.mojang.blaze3d.vertex.DefaultVertexFormat;
import com.mojang.blaze3d.vertex.Tesselator;
import com.mojang.blaze3d.vertex.VertexConsumer;
import com.mojang.blaze3d.vertex.VertexFormat;
import com.nier.automata.core.Glow;
import net.minecraft.client.Camera;
import net.minecraft.client.multiplayer.ClientLevel;
import net.minecraft.client.particle.ParticleProvider;
import net.minecraft.client.particle.ParticleRenderType;
import net.minecraft.client.particle.SpriteSet;
import net.minecraft.client.particle.TextureSheetParticle;
import net.minecraft.client.renderer.GameRenderer;
import net.minecraft.client.renderer.texture.TextureAtlas;
import net.minecraft.client.renderer.texture.TextureManager;
import net.minecraft.util.Mth;
import net.minecraft.world.phys.Vec3;

/** Soft additive mote, velocity-stretched spark, or alpha-blended smoke puff. */
public final class GlowParticle extends TextureSheetParticle {
    /** Set by RegisterShadersEvent: textured quads without the vanilla alpha cut-off; the second one also reads the light map. */
    static net.minecraft.client.renderer.ShaderInstance soft, softParticle;
    public static void shaders(net.minecraftforge.client.event.RegisterShadersEvent e) throws java.io.IOException {
        e.registerShader(new net.minecraft.client.renderer.ShaderInstance(e.getResourceProvider(), id("soft"), DefaultVertexFormat.POSITION_COLOR_TEX), s -> soft = s);
        e.registerShader(new net.minecraft.client.renderer.ShaderInstance(e.getResourceProvider(), id("soft_particle"), DefaultVertexFormat.PARTICLE), s -> softParticle = s);
    }
    private static net.minecraft.resources.ResourceLocation id(String p) { return new net.minecraft.resources.ResourceLocation(com.nier.automata.NierAutomata.MODID, p); }

    /** Filtered full-size textures instead of the pixelated particle atlas. */
    private record Sheet(String tex, boolean add) implements ParticleRenderType {
        @Override public void begin(BufferBuilder b, TextureManager t) {
            RenderSystem.depthMask(false); RenderSystem.enableBlend();
            if (add) RenderSystem.blendFunc(com.mojang.blaze3d.platform.GlStateManager.SourceFactor.SRC_ALPHA, com.mojang.blaze3d.platform.GlStateManager.DestFactor.ONE); else RenderSystem.defaultBlendFunc();
            var loc = id("textures/vfx/" + tex + ".png"); t.getTexture(loc).setFilter(true, false);
            RenderSystem.setShader(() -> softParticle); RenderSystem.setShaderTexture(0, loc);
            b.begin(VertexFormat.Mode.QUADS, DefaultVertexFormat.PARTICLE);
        }
        @Override public void end(Tesselator t) { t.end(); RenderSystem.defaultBlendFunc(); RenderSystem.depthMask(true); }
        @Override public String toString() { return "NIER_" + tex; }
    }
    private static final ParticleRenderType[] SHEETS = {new Sheet("flare", true), new Sheet("streak", true), new Sheet("smoke", false)};
    private final int quad = random.nextInt(4);                     // smoke sheet = 2 x 2 puffs
    private final Glow o; private final float base, spin;

    GlowParticle(ClientLevel l, double x, double y, double z, double vx, double vy, double vz, Glow o, SpriteSet sprites) {
        super(l, x, y, z); this.o = o; setSprite(sprites.get(o.style(), 2)); hasPhysics = o.style() == Glow.SPARK;
        float r = random.nextFloat(); lifetime = Math.max(2, (int) (o.life() * (0.65f + 0.7f * r)));
        if (o.style() == Glow.SPARK) { xd = vx + (random.nextDouble() - .5) * 0.06; yd = vy + random.nextDouble() * 0.06; zd = vz + (random.nextDouble() - .5) * 0.06; gravity = 0.55f; friction = 0.93f; base = 0.035f * o.size(); }
        else if (o.style() == Glow.SMOKE) { xd = vx * 0.6; yd = vy * 0.6 + 0.018 + 0.015 * r; zd = vz * 0.6; friction = 0.94f; base = 0.28f * o.size() * (0.8f + 0.5f * r); }
        else { xd = vx * 0.5; yd = vy * 0.5 + 0.004; zd = vz * 0.5; friction = 0.9f; base = 0.095f * o.size() * (0.8f + 0.4f * r); }
        spin = (random.nextFloat() - 0.5f) * 0.06f; roll = oRoll = o.style() == Glow.SMOKE ? random.nextFloat() * 6.28f : 0; tint(0);
    }
    private void tint(float k) {
        int a = o.from(), b = o.to();
        setColor(Mth.lerp(k, a >> 16 & 255, b >> 16 & 255) / 255f, Mth.lerp(k, a >> 8 & 255, b >> 8 & 255) / 255f, Mth.lerp(k, a & 255, b & 255) / 255f);
    }
    @Override public void tick() { super.tick(); oRoll = roll; if (o.style() == Glow.SMOKE) roll += spin; }
    @Override public ParticleRenderType getRenderType() { return SHEETS[o.style()]; }
    private float uv(int bit, int hi) { return o.style() == Glow.SMOKE ? ((quad >> bit & 1) + hi) * 0.5f : hi; }
    @Override protected float getU0() { return uv(0, 0); }
    @Override protected float getU1() { return uv(0, 1); }
    @Override protected float getV0() { return uv(1, 0); }
    @Override protected float getV1() { return uv(1, 1); }
    @Override protected int getLightColor(float pt) { return o.style() == Glow.SMOKE ? super.getLightColor(pt) : 0xF000F0; }
    @Override public float getQuadSize(float pt) {
        float k = (age + pt) / lifetime;
        return o.style() == Glow.SMOKE ? base * (0.7f + 1.5f * (float) Math.sqrt(k)) : base * (k < 0.15f ? 0.6f + k * 2.7f : 1f - 0.75f * (k - 0.15f) / 0.85f);
    }
    @Override public void render(VertexConsumer vc, Camera cam, float pt) {
        float k = Math.min(1, (age + pt) / lifetime); tint(k);
        double cx = Mth.lerp(pt, xo, x) - cam.getPosition().x, cy = Mth.lerp(pt, yo, y) - cam.getPosition().y, cz = Mth.lerp(pt, zo, z) - cam.getPosition().z;
        float near = Mth.clamp((float) Math.sqrt(cx * cx + cy * cy + cz * cz) / (1.3f + getQuadSize(pt) * 1.6f) - 0.35f, 0, 1);       // fade out right in front of the lens
        alpha = near * (o.style() == Glow.SMOKE ? 0.36f * (1 - k) * Math.min(1, k * 8) : 1 - k * k);
        if (alpha < 0.01f) return;
        if (o.style() != Glow.SPARK) { super.render(vc, cam, pt); return; }
        Vec3 v = new Vec3(xd, yd, zd); double sp = v.length(); if (sp < 1e-4) return;
        Vec3 dir = v.scale(1 / sp), to = new Vec3(cx, cy, cz).normalize(), side = dir.cross(to); if (side.lengthSqr() < 1e-4) return;
        float w = getQuadSize(pt); side = side.normalize().scale(w); Vec3 len = dir.scale(w * 2 + Math.min(1.1, sp * 1.6));
        int light = getLightColor(pt); float u0 = getU0(), u1 = getU1(), v0 = getV0(), v1 = getV1();
        vc.vertex(cx - len.x - side.x, cy - len.y - side.y, cz - len.z - side.z).uv(u0, v1).color(rCol, gCol, bCol, alpha).uv2(light).endVertex();
        vc.vertex(cx - len.x + side.x, cy - len.y + side.y, cz - len.z + side.z).uv(u1, v1).color(rCol, gCol, bCol, alpha).uv2(light).endVertex();
        vc.vertex(cx + len.x + side.x, cy + len.y + side.y, cz + len.z + side.z).uv(u1, v0).color(rCol, gCol, bCol, alpha).uv2(light).endVertex();
        vc.vertex(cx + len.x - side.x, cy + len.y - side.y, cz + len.z - side.z).uv(u0, v0).color(rCol, gCol, bCol, alpha).uv2(light).endVertex();
    }

    public record Provider(SpriteSet sprites) implements ParticleProvider<Glow> {
        @Override public net.minecraft.client.particle.Particle createParticle(Glow o, ClientLevel l, double x, double y, double z, double vx, double vy, double vz) { return new GlowParticle(l, x, y, z, vx, vy, vz, o, sprites); }
    }
}
