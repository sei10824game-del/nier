package com.nier.automata.unit.ally;

import static com.nier.automata.unit.ally.ResistanceUnit.*;

import com.nier.automata.client.AnimClip;
import com.nier.automata.client.AnimClip.Ease;
import com.nier.automata.unit.ally.Clips.Pose;
import java.util.Map;
import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.world.entity.EntityType;
import net.minecraftforge.client.event.EntityRenderersEvent;

/** Resistance soldier: original design - olive field jacket, scarf, bandana, patched trousers; spear or rifle. */
public final class ResistanceClient {
    static final String ID = "ally_resistance_soldier";

    static Map<Integer, AnimClip> clips() {
        // underhand grenade lob: reach back with the left hand, step, release at t=14
        Pose reach = Clips.P().r("leftArm", 0.9f, 0, -0.4f).r("torso", -0.1f, -0.5f, 0).r("head", 0, 0.4f, 0).p("body", 0, 1.2f, 1.5f)
                .r("rightArm", -0.6f, 0.3f, 0.2f).r("rightLeg", 0.4f, 0, 0).r("leftLeg", -0.3f, 0, 0);
        Pose release = Clips.P().r("leftArm", -2.2f, 0.2f, -0.2f).r("torso", 0.2f, 0.4f, 0).r("head", -0.2f, -0.2f, 0).p("body", 0, 0.8f, -2)
                .r("rightArm", 0.3f, 0, 0.3f).r("rightLeg", -0.5f, 0, 0).r("leftLeg", 0.4f, 0, 0);
        return Map.of(
            THRUST, Clips.thrust(20, 12),
            SWEEP, Clips.seq(22).key(7, Clips.slashWind(-1).with(Clips.P().r("weapon", 0, 0, 0))).key(12, Clips.slashHit(-1).with(Clips.P().r("weapon", 0, 0, 0)), Ease.OUT)
                    .key(16, Clips.slashFollow(-1).with(Clips.P().r("weapon", 0, 0, 0))).build(),
            BURST, Clips.shoot(32, 8, 26, 3),
            GRENADE, Clips.seq(24).key(8, reach).key(14, release, Ease.OUT).key(18, release).build());
    }

    static class Model extends AllyClient.Model<ResistanceUnit> {
        Model(ModelPart r) { super(r, clips()); }
        @Override protected void idle(ResistanceUnit e, float ls, float la, float age, float yaw, float pitch) {
            super.idle(e, ls, la, age, yaw, pitch);
            b("spear").visible = e.getForm() == 0; b("gun").visible = e.getForm() == 1;
        }
    }

    public static void renderers(EntityRenderersEvent.RegisterRenderers e, EntityType<ResistanceUnit> t) {
        AllyClient.renderer(e, t, ID, 0.5f, u -> AllyClient.tex(ID), Model::new);
    }
}
