package com.nier.automata.unit.machine.client;

import com.nier.automata.client.NierModel;
import com.nier.automata.unit.machine.MachineUnit;
import com.nier.automata.unit.machine.MachineVariant.Skin;
import java.util.Set;
import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.util.Mth;

/** Shared by all machine archetypes: yellow lamps turn red while the machine is hostile, long shields stay upright. */
abstract class MachineModel extends NierModel<MachineUnit> {
    /** Skins whose emissive colour is not the ordinary yellow lamp. */
    private static final Set<Skin> OWN_LIGHT = Set.of(Skin.HACKED, Skin.FLIGHT_W, Skin.FLIGHT_B, Skin.SHADE, Skin.SILVERB, Skin.SILVER, Skin.ROC, Skin.JACK, Skin.LOUISE,
            Skin.WENDY, Skin.HOOK, Skin.STONE, Skin.SCORPION, Skin.WOLF, Skin.BLUE, Skin.CUBE, Skin.GEPPETTO, Skin.BEEPY);

    MachineModel(ModelPart root) { super(root); }

    @Override public float[] glowTint(MachineUnit e, float age) {
        float[] c = super.glowTint(e, age);
        if (e.isAggressive() && !OWN_LIGHT.contains(e.v.skin())) { float k = 1f + 0.15f * Mth.sin(age * 0.5f); return new float[]{Math.min(1, c[0] * 1.1f * k), c[1] * 0.26f, c[2] * 0.2f}; }
        return c;
    }
    /** Clockwork curiosity: the head snaps to a new angle every couple of seconds, holds it, and stops looking around once hostile. */
    @Override protected void after(MachineUnit e, float age) {
        levelShield();
        ModelPart pole = pole(e);
        if (pole != null) pole.xRot = Mth.lerp(Math.min(1, (e.skillTime + age - e.tickCount) / 5f), pole.xRot, -(bone("body").xRot + bone("rightArm").xRot + bone("rightForearm").xRot));
        ModelPart h = bone("head"), b = bone("body");
        float calm = (1 - e.guard) * (e.isCasting() ? 0 : 1), t = age / 44f + e.getId() * 0.37f, f = Mth.clamp((t - Mth.floor(t)) * 9f, 0, 1); f = f * f * (3 - 2 * f);
        h.yRot += Mth.lerp(f, twitch(Mth.floor(t) - 1), twitch(Mth.floor(t))) * 0.55f * calm; h.zRot += Mth.lerp(f, twitch(Mth.floor(t) + 40), twitch(Mth.floor(t) + 41)) * 0.28f * calm;
        if (e.hurtTime > 0) { float k = (e.hurtTime - (age - e.tickCount)) / 10f; b.zRot += Mth.sin(k * 12f) * 0.10f * k; b.xRot -= Mth.sin(k * Mth.PI) * 0.12f; }
    }
    /** The pole arm that must stay level during the current thrust, or null. */
    protected ModelPart pole(MachineUnit e) { return null; }
    private static float twitch(int n) { float x = Mth.sin(n * 127.1f) * 43758.547f; return (x - Mth.floor(x)) * 2 - 1; }
    /** Cancels the arm pitch on a tower shield hanging from the left forearm. */
    private void levelShield() {
        ModelPart s = bone("shield");
        if (s.visible) s.xRot -= bone("leftArm").xRot + bone("leftForearm").xRot - 0.2f;
    }
}
