package com.nier.automata.unit.ally;

import static com.nier.automata.unit.ally.YorhaSoldierUnit.*;

import com.nier.automata.client.AnimClip;
import java.util.Map;
import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.world.entity.EntityType;
import net.minecraftforge.client.event.EntityRenderersEvent;

/** Client side of the YoRHa soldier: visored trooper in a black field coat, three loadouts (original design). */
public final class YorhaSoldierClient {
    static final String ID = "ally_yorha_soldier";

    static Map<Integer, AnimClip> clips() {
        return Map.of(
            COMBO, Clips.combo(28, true, 6, 12, 18, 23),
            DASH, Clips.dashStrike(18, 12),
            FLURRY, Clips.flurry(28, 8, 20, 4),
            CHARGE, Clips.thrust(22, 14),
            BURST, Clips.shoot(30, 8, 24, 4),
            BASH, Clips.seq(16).key(5, Clips.thrustWind()).key(9, Clips.thrustHit(), AnimClip.Ease.OUT).key(12, Clips.thrustHit()).build(),
            POD_GUN, Clips.podShoot(30, 6, 26, 2),
            EVADE, Clips.evade(10),
            YorhaHeavyUnit.CANNON, Clips.shoot(40, 14, 17, 3));
    }

    static class Model extends AllyClient.Model<YorhaSoldierUnit> {
        Model(ModelPart r) { super(r, clips()); }
        @Override protected void idle(YorhaSoldierUnit e, float ls, float la, float age, float yaw, float pitch) {
            super.idle(e, ls, la, age, yaw, pitch);
            b("sword").visible = e.getForm() == 0; b("spear").visible = e.getForm() == 1; b("gun").visible = e.getForm() == 2;
        }
    }

    public static void renderers(EntityRenderersEvent.RegisterRenderers e, EntityType<YorhaSoldierUnit> t) {
        AllyClient.renderer(e, t, ID, 0.5f, u -> AllyClient.tex(ID), Model::new);
    }
    public static void renderers(EntityRenderersEvent.RegisterRenderers e, String id, EntityType<YorhaSoldierUnit> t) {
        AllyClient.renderer(e, t, id, 0.6f, u -> AllyClient.tex(id), Model::new);
    }
}
