package com.nier.automata.client;

import com.mojang.blaze3d.vertex.PoseStack;
import com.mojang.blaze3d.vertex.VertexConsumer;
import com.mojang.math.Axis;
import com.nier.automata.NierAutomata;
import com.nier.automata.core.Shot;
import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.client.renderer.MultiBufferSource;
import net.minecraft.client.renderer.RenderType;
import net.minecraft.client.renderer.entity.EntityRenderer;
import net.minecraft.client.renderer.entity.EntityRendererProvider;
import net.minecraft.client.renderer.texture.OverlayTexture;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.util.Mth;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.phys.Vec3;
import org.joml.Matrix4f;

/** NieR style bullets: solid glowing balls with a white core, halo and ghost tail; missiles, shells and mines use small meshes. */
public final class ShotRenderer<T extends Entity & Shot> extends EntityRenderer<T> {
    private static ResourceLocation rl(String p) { return new ResourceLocation(NierAutomata.MODID, "textures/" + p + ".png"); }
    private static final RenderType BODY = RenderType.entityTranslucentEmissive(rl("vfx/orb")), CORE = RenderType.entityTranslucentEmissive(rl("vfx/orbcore")),
            EGO = RenderType.entityTranslucentEmissive(rl("vfx/egoorb")), BOLT = RenderType.entityTranslucentEmissive(rl("vfx/egobolt"));
    private static final String[] MESH = {null, "shot_missile", "shot_shell", "shot_mine"};
    private final ModelPart[] mesh = new ModelPart[4];

    public ShotRenderer(EntityRendererProvider.Context c) { super(c); for (int i = 1; i < 4; i++) mesh[i] = Meshes.load(MESH[i]); }

    @Override public void render(T e, float yaw, float pt, PoseStack ps, MultiBufferSource buf, int light) {
        float t = e.tickCount + pt, r = e.radius(); int rgb = e.color(), look = e.look(); Vec3 v = e.getDeltaMovement();
        ps.pushPose(); ps.translate(0, e.getBbHeight() * 0.5, 0);
        if (look >= 1 && look <= 3) {
            ps.pushPose();
            if (look == Shot.MINE) ps.translate(0, -e.getBbHeight() * 0.5, 0);
            else if (v.lengthSqr() > 1e-5) { ps.mulPose(Axis.YP.rotationDegrees((float) (Mth.atan2(v.x, v.z) * Mth.RAD_TO_DEG))); ps.mulPose(Axis.XP.rotationDegrees((float) (-Mth.atan2(v.y, v.horizontalDistance()) * Mth.RAD_TO_DEG))); ps.mulPose(Axis.ZP.rotationDegrees(t * 18)); }
            ps.scale(1, -1, -1);
            ResourceLocation tex = rl("entity/" + MESH[look]);
            mesh[look].render(ps, buf.getBuffer(RenderType.entityCutoutNoCull(tex)), light, OverlayTexture.NO_OVERLAY);
            boolean on = look != Shot.MINE || (int) t % 8 < 4;
            if (on) { Meshes.glowPass = true; mesh[look].render(ps, buf.getBuffer(RenderType.eyes(rl("entity/" + MESH[look] + "_glow"))), 0xF000F0, OverlayTexture.NO_OVERLAY); Meshes.glowPass = false; }
            ps.popPose();
            if (look != Shot.MINE && v.lengthSqr() > 1e-5) {                     // exhaust
                Vec3 b = v.normalize().scale(-0.32); float fl = 0.22f + 0.07f * Mth.sin(t * 5);
                board(ps, buf.getBuffer(Vfx.FLARE), b, fl * 1.6f, 0, 0xff7a28, 0.9f); board(ps, buf.getBuffer(Vfx.FLARE), b.scale(1.7), fl, 0, 0xff4a10, 0.7f);
            } else if (on) board(ps, buf.getBuffer(Vfx.FLARE), new Vec3(0, 0.05, 0), 0.4f, 0, rgb, 0.9f);
        } else if (look == Shot.SCRAP) {                                         // torn out block or machinery, tumbling
            float s = r * 1.7f; ps.mulPose(Axis.YP.rotation(t * 0.16f + e.getId())); ps.mulPose(Axis.XP.rotation(t * 0.11f + e.getId())); ps.scale(s, s, s); ps.translate(-0.5, -0.5, -0.5);
            net.minecraft.client.Minecraft.getInstance().getBlockRenderer().renderSingleBlock(net.minecraft.world.level.block.Block.stateById(rgb), ps, buf, light, OverlayTexture.NO_OVERLAY);
        } else if (look == Shot.HOOP) {                                          // infecting ring
            for (int i = 0; i < 3; i++) board(ps, buf.getBuffer(Vfx.RING), Vec3.ZERO, r * (1.5f - 0.3f * i + 0.12f * Mth.sin(t * 0.4f + i)), t * (i % 2 == 0 ? 0.12f : -0.2f), i == 1 ? 0xffffff : rgb, 0.95f);
            board(ps, buf.getBuffer(Vfx.FLARE), Vec3.ZERO, r * 1.5f, 0, rgb, 0.3f);
        } else if (look == Shot.EGO) {                                           // red girls: big glassy sphere with lightning crawling inside
            r *= Mth.clamp(t / 8f, 0.1f, 1f) * (1 + 0.03f * Mth.sin(t * 0.5f)); int z = (int) (t / 3f) * 7 + e.getId() * 31;
            board(ps, buf.getBuffer(Vfx.FLARE), Vec3.ZERO, r * 1.7f, 0, 0xff2018, 0.4f);
            solid(ps, buf.getBuffer(EGO), r, 0xffffff, t * 0.02f + e.getId());
            solid(ps, buf.getBuffer(BOLT), r, z % 4 == 0 ? 0x9090ff : 0xffffff, z * 1.3f);
        } else {
            float p = 1 + 0.06f * Mth.sin(t * 0.9f), in = Mth.clamp(t / 3f, 0.3f, 1f); r *= p * in;
            if (v.lengthSqr() > 0.003) for (int i = 4; i >= 1; i--) board(ps, buf.getBuffer(Vfx.FLARE), v.scale(-0.42 * i), r * (1.9f - 0.3f * i), 0, rgb, 0.5f - 0.09f * i);
            board(ps, buf.getBuffer(Vfx.FLARE), Vec3.ZERO, r * 2.5f, 0, rgb, 0.75f);
            solid(ps, buf.getBuffer(BODY), r, look == Shot.WELL ? 0x180820 : rgb, 0);
            if (look == Shot.WELL) for (int i = 0; i < 3; i++) board(ps, buf.getBuffer(Vfx.RING), Vec3.ZERO, r * (1.25f + 0.9f * (1 - ((t * 0.05f + i / 3f) % 1))), t * 0.1f + i, rgb, ((t * 0.05f + i / 3f) % 1));
            else solid(ps, buf.getBuffer(CORE), r, 0xffffff, 0);
        }
        ps.popPose();
        super.render(e, yaw, pt, ps, buf, light);
    }

    private void board(PoseStack ps, VertexConsumer vc, Vec3 at, float s, float roll, int rgb, float a) {
        ps.pushPose(); ps.translate(at.x, at.y, at.z); ps.mulPose(entityRenderDispatcher.cameraOrientation()); ps.mulPose(Axis.ZP.rotation(roll)); Matrix4f m = ps.last().pose();
        for (int i = 0; i < 4; i++) { float x = i == 1 || i == 2 ? 1 : -1, y = i >= 2 ? 1 : -1; vc.vertex(m, x * s, y * s, 0).color(rgb >> 16 & 255, rgb >> 8 & 255, rgb & 255, (int) (Mth.clamp(a, 0, 1) * 255)).uv(x * .5f + .5f, y * .5f + .5f).endVertex(); }
        ps.popPose();
    }
    private void solid(PoseStack ps, VertexConsumer vc, float s, int rgb, float roll) {
        ps.pushPose(); ps.mulPose(entityRenderDispatcher.cameraOrientation()); ps.mulPose(Axis.ZP.rotation(roll)); var p = ps.last();
        for (int i = 0; i < 4; i++) { float x = i == 1 || i == 2 ? 1 : -1, y = i >= 2 ? 1 : -1; vc.vertex(p.pose(), x * s, y * s, 0).color(rgb >> 16 & 255, rgb >> 8 & 255, rgb & 255, 255).uv(x * .5f + .5f, .5f - y * .5f).overlayCoords(OverlayTexture.NO_OVERLAY).uv2(0xF000F0).normal(p.normal(), 0, 1, 0).endVertex(); }
        ps.popPose();
    }
    @Override public ResourceLocation getTextureLocation(T e) { return rl("vfx/orb"); }
}
