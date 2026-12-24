package com.nier.automata.unit.ally;

import static com.nier.automata.unit.ally.ReplicantUnit.*;

import com.mojang.blaze3d.vertex.PoseStack;
import com.mojang.math.Axis;
import com.nier.automata.client.AnimClip;
import com.nier.automata.client.Meshes;
import com.nier.automata.client.NierModel;
import com.nier.automata.client.NierRenderer;
import java.util.Map;
import java.util.Set;
import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.client.renderer.MultiBufferSource;
import net.minecraft.client.renderer.entity.RenderLayerParent;
import net.minecraft.client.renderer.entity.layers.RenderLayer;
import net.minecraft.util.Mth;
import net.minecraft.world.entity.EntityType;
import net.minecraftforge.client.event.EntityRenderersEvent;

/** Client side of the Replicant humans: swords toggled by kit (0 sword, 1 greatsword, 2 twin swords, 3 none). */
public final class ReplicantClient {
    static Map<Integer, AnimClip> clips() {
        return Map.ofEntries(
            Map.entry(COMBO, Clips.combo(28, true, 6, 12, 18, 23)), Map.entry(DASH, Clips.dashStrike(18, 12)),
            Map.entry(BLAST, Clips.cast(36, 14)), Map.entry(BLAST_E, Clips.cast(36, 14)), Map.entry(LANCE, Clips.cast(44, 14)),
            Map.entry(EVADE, Clips.evade(10)), Map.entry(HEAVY, Clips.overhead(36, 18)), Map.entry(SPIN, Clips.spin(36, 10, 28, 2)),
            Map.entry(DUAL, Clips.combo(24, true, 4, 8, 12, 16, 20)), Map.entry(DANCE, Clips.spin(30, 8, 24, 3)),
            Map.entry(RING, Clips.cast(40, 16)), Map.entry(BEAM, Clips.cast(44, 18)));
    }

    static class Model extends AllyClient.Model<ReplicantUnit> {
        Model(ModelPart r) { super(r, clips()); }
        @Override protected void idle(ReplicantUnit e, float ls, float la, float age, float yaw, float pitch) {
            super.idle(e, ls, la, age, yaw, pitch);
            int k = e.getForm();
            b("sword").visible = k == 0 || k == 2; b("great").visible = k == 1; b("sword2").visible = k == 2; b("longhair").visible = k == 1 || k == 2;
        }
    }

    /** Grimoire Weiss at the Niers' side, Noir at the Shadowlords': shut while travelling, ajar in a fight, wide open while casting. */
    static final class Book extends RenderLayer<ReplicantUnit, NierModel<ReplicantUnit>> {
        private static final Set<Integer> SPELLS = Set.of(BLAST, BLAST_E, LANCE, RING, BEAM);
        private final ModelPart root = Meshes.bake(GrimoireClient.ID); private final Map<String, ModelPart> b = Meshes.of(root).bones(); private final String kind;
        Book(RenderLayerParent<ReplicantUnit, NierModel<ReplicantUnit>> p, String kind) {
            super(p); this.kind = kind;
            for (String k : new String[]{"weiss", "noir", "rubrum"}) b.get(k).visible = k.equals(kind);
        }
        @Override public void render(PoseStack ps, MultiBufferSource buf, int light, ReplicantUnit e, float ls, float la, float pt, float age, float yaw, float pitch) {
            if (e.isInvisible() || e.deathTime > 0) return;
            boolean spell = SPELLS.contains(e.getSkillId()); float t = e.skillTime + pt, cast = spell ? Math.min(1, Math.min(t / 6f, 3)) : 0, open = Math.max(e.guard * 0.10f, cast);
            b.get(kind + "F").zRot = open * 2.2f; b.get(kind + "B").zRot = -open * 0.5f; b.get("muzzle").visible = spell; b.get("muzzle").zRot = age * 0.15f;
            ps.pushPose();
            ps.translate(-0.85 + 0.12 * Math.sin(age * 0.03), -0.25 + 0.05 * Math.sin(age * 0.09) - 0.15 * cast, 0.35 - 0.75 * cast + la * 0.3);
            ps.mulPose(Axis.YP.rotation(-0.35f + 0.25f * Mth.sin(age * 0.04f) * (1 - cast) + yaw * Mth.DEG_TO_RAD * 0.5f)); ps.mulPose(Axis.XP.rotation(pitch * Mth.DEG_TO_RAD * 0.5f + la * 0.3f)); ps.mulPose(Axis.ZP.rotation(0.06f * Mth.sin(age * 0.07f)));
            ps.scale(0.55f, 0.55f, 0.55f); ps.translate(0, -1, 0);
            Meshes.draw(root, AllyClient.tex(GrimoireClient.ID), ps, buf, light); ps.popPose();
        }
    }

    public static void renderers(EntityRenderersEvent.RegisterRenderers e, String id, EntityType<ReplicantUnit> t) {
        e.registerEntityRenderer(t, ctx -> {
            var r = new NierRenderer<ReplicantUnit>(ctx, 0.5f, u -> AllyClient.tex(id), new Model(Meshes.bake(id)));
            if (id.contains("_nier_") || id.contains("_shadowlord_")) r.addLayer(new Book(r, id.contains("_nier_") ? "weiss" : "noir"));
            return r;
        });
    }
}
