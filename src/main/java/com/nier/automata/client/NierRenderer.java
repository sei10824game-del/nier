package com.nier.automata.client;

import com.mojang.blaze3d.vertex.PoseStack;
import com.mojang.math.Axis;
import com.nier.automata.core.Faction;
import com.nier.automata.core.NierUnit;
import java.util.function.Function;
import net.minecraft.client.renderer.MultiBufferSource;
import net.minecraft.client.renderer.RenderType;
import net.minecraft.client.renderer.entity.EntityRendererProvider;
import net.minecraft.client.renderer.entity.MobRenderer;
import net.minecraft.client.renderer.entity.layers.RenderLayer;
import net.minecraft.client.renderer.texture.OverlayTexture;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.util.Mth;

/** Renderer that swaps the model by unit form (models[form], clamped) and textures via a function. Adds level of detail, weapon trails and death poses. */
public class NierRenderer<T extends NierUnit> extends MobRenderer<T, NierModel<T>> {
    private static final double LOD_NEAR = 18;
    private final NierModel<T>[] models;
    private final Function<T, ResourceLocation> tex;

    @SafeVarargs
    public NierRenderer(EntityRendererProvider.Context ctx, float shadow, Function<T, ResourceLocation> tex, NierModel<T>... models) {
        super(ctx, models[0], shadow);
        this.models = models; this.tex = tex;
        addLayer(new GlowLayer<>(this, tex));
    }
    @Override public void render(T e, float yaw, float pt, PoseStack ps, MultiBufferSource buf, int light) {
        this.model = models[Math.min(Math.max(e.getForm(), 0), models.length - 1)];
        double far = LOD_NEAR * e.detail() * Math.max(1, e.getBbHeight() * 0.5);
        Meshes.lod = entityRenderDispatcher.distanceToSqr(e) > far * far ? 1 : 0;
        Trails.begin(e, pt);
        super.render(e, yaw, pt, ps, buf, light);
        Trails.end(e, pt, ps, buf);
        Meshes.lod = 0;
    }
    /** 0..1 = how strongly the whole body glows red-hot. */
    protected float heat(T e, float age) { return 0; }
    @Override public ResourceLocation getTextureLocation(T e) { return tex.apply(e); }

    /** Machines topple with a jolt, androids drop to their knees and fall forward. */
    @Override protected void setupRotations(T e, PoseStack ps, float age, float yaw, float pt) {
        if (e.deathTime <= 0) { super.setupRotations(e, ps, age, yaw, pt); return; }
        ps.mulPose(Axis.YP.rotationDegrees(180f - yaw));
        float d = Mth.clamp((e.deathTime + pt - 1f) / 18f, 0, 1), k = d * d * (3 - 2 * d);
        if (e.faction() == Faction.MACHINE) {
            float shake = (1 - d) * Mth.sin((e.deathTime + pt) * 2.4f) * 7f;
            ps.mulPose(Axis.ZP.rotationDegrees(shake)); ps.mulPose(Axis.XP.rotationDegrees(-78f * k * k)); ps.translate(0, 0.05f * Mth.sin(d * Mth.PI), 0);
        } else ps.mulPose(Axis.XP.rotationDegrees(-86f * k * d));
    }

    /** Emissive overlay: draws "<texture>_glow.png" at full brightness (eyes, cores, lasers stay lit in the dark). */
    static final class GlowLayer<T extends NierUnit> extends RenderLayer<T, NierModel<T>> {
        private final Function<T, ResourceLocation> tex;
        private final java.util.Map<ResourceLocation, ResourceLocation> glow = new java.util.HashMap<>();
        private final NierRenderer<T> owner;
        GlowLayer(NierRenderer<T> p, Function<T, ResourceLocation> tex) { super(p); this.tex = tex; owner = p; }
        @Override public void render(PoseStack ps, MultiBufferSource buf, int light, T e, float a, float b, float pt, float age, float yaw, float pitch) {
            if (e.isInvisible()) return;
            ResourceLocation g = glow.computeIfAbsent(tex.apply(e), t -> new ResourceLocation(t.getNamespace(), t.getPath().replace(".png", "_glow.png")));
            float heat = owner.heat(e, age);
            if (heat > 0) getParentModel().renderToBuffer(ps, buf.getBuffer(RenderType.eyes(tex.apply(e))), 0xF000F0, OverlayTexture.NO_OVERLAY, heat, heat * 0.42f, heat * 0.12f, 1f);
            float[] c = getParentModel().glowTint(e, age);
            float dying = e.deathTime > 0 ? Math.max(0, 1 - e.deathTime / 14f) * (e.deathTime % 4 < 2 ? 1f : 0.35f) : 1f;
            Meshes.glowPass = true;
            try { getParentModel().renderToBuffer(ps, buf.getBuffer(RenderType.eyes(g)), 0xF000F0, OverlayTexture.NO_OVERLAY, Math.min(1, c[0] * dying), Math.min(1, c[1] * dying), Math.min(1, c[2] * dying), 1f); }
            finally { Meshes.glowPass = false; }
        }
    }
}
