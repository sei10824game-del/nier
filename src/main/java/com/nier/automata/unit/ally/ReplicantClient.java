package com.nier.automata.unit.ally;

import static com.nier.automata.unit.ally.ReplicantUnit.*;

import com.nier.automata.client.AnimClip;
import java.util.Map;
import net.minecraft.client.model.geom.ModelPart;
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

    public static void renderers(EntityRenderersEvent.RegisterRenderers e, String id, EntityType<ReplicantUnit> t) {
        AllyClient.renderer(e, t, id, 0.5f, u -> AllyClient.tex(id), Model::new);
    }
}
