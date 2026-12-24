package com.nier.automata.unit.ally;

import static com.nier.automata.unit.ally.CommanderUnit.*;

import com.nier.automata.client.AnimClip;
import com.nier.automata.client.AnimClip.Ease;
import com.nier.automata.unit.ally.Clips.Pose;
import java.util.Map;
import net.minecraft.world.entity.EntityType;
import net.minecraftforge.client.event.EntityRenderersEvent;

/** Commander: original design - white officer's long coat with gold trim, peaked cap, sabre. */
public final class CommanderClient {
    static final String ID = "ally_commander";

    static Map<Integer, AnimClip> clips() {
        Pose salute = Clips.P().r("rightArm", -2.4f, -0.6f, 0.2f).r("weapon", 1.2f, 0, 0).r("leftArm", 0.1f, 0, -0.1f).r("head", -0.15f, 0, 0).r("torso", -0.1f, 0, 0);
        Pose raise = Clips.P().r("rightArm", -3.0f, 0.1f, 0.15f).r("weapon", 1.2f, 0, 0).r("leftArm", 0.3f, 0, -0.5f).r("head", -0.45f, 0, 0).r("torso", -0.2f, 0, 0).p("body", 0, -0.5f, 0);
        return Map.of(
            COMBO, Clips.combo(26, false, 6, 12, 19),
            LUNGE, Clips.thrust(20, 13),
            RIPOSTE, Clips.seq(18).key(3, Clips.backstep(), Ease.OUT).key(7, Clips.guard()).key(9, Clips.thrustWind()).key(11, Clips.thrustHit(), Ease.OUT).key(14, Clips.thrustHit()).build(),
            RALLY, Clips.seq(30).key(6, salute).key(12, salute.with(Clips.P().p("body", 0, 0.5f, 0))).key(14, raise, Ease.OUT).key(24, raise).build());
    }

    public static void renderers(EntityRenderersEvent.RegisterRenderers e, EntityType<CommanderUnit> t) {
        AllyClient.renderer(e, t, ID, 0.5f, u -> AllyClient.tex(ID), r -> new AllyClient.Model<>(r, clips()));
    }
}
