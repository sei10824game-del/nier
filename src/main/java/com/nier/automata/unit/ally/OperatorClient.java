package com.nier.automata.unit.ally;

import static com.nier.automata.unit.ally.OperatorUnit.*;

import com.nier.automata.client.AnimClip;
import com.nier.automata.client.AnimClip.Ease;
import com.nier.automata.unit.ally.Clips.Pose;
import java.util.Map;
import net.minecraft.world.entity.EntityType;
import net.minecraftforge.client.event.EntityRenderersEvent;

/** Operators: original design - long veil-hood, ankle-length dress, headset; one mesh, two textures (6O light / 21O dark). */
public final class OperatorClient {
    static Map<Integer, AnimClip> clips() {
        Pose type = Clips.P().r("rightArm", -0.9f, -0.4f, 0).r("leftArm", -0.9f, 0.4f, 0).r("head", 0.25f, 0, 0).p("pod", 0, 2, -4);
        Pose pulse = Clips.castRaise().with(Clips.P().p("pod", 0, -6, -2));
        return Map.of(
            POD_GUN, Clips.podShoot(30, 8, 26, 3),
            REPAIR, Clips.seq(36).key(6, type).key(16, type.with(Clips.P().p("body", 0, 0.5f, 0))).key(20, pulse, Ease.OUT).key(28, pulse).build(),
            SHIELD, Clips.seq(30).key(6, type).key(12, Clips.P().r("rightArm", -1.8f, -0.3f, 0.6f).r("leftArm", -1.8f, 0.3f, -0.6f).p("pod", 0, -2, -6))
                    .key(16, Clips.castRelease().with(Clips.P().p("pod", 0, -6, -3)), Ease.OUT).key(24, Clips.castRelease()).build(),
            EVADE, Clips.evade(10));
    }

    public static void renderers(EntityRenderersEvent.RegisterRenderers e, EntityType<OperatorUnit> t, String id) {
        AllyClient.renderer(e, t, id, 0.5f, u -> AllyClient.tex(id), r -> new AllyClient.Model<>(r, clips()));
    }
}
