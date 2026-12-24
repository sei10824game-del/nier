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
    /** Cancels the arm pitch on a tower shield hanging from the left forearm. */
    protected final void levelShield() {
        ModelPart s = bone("shield");
        if (s.visible) s.xRot -= bone("leftArm").xRot + bone("leftForearm").xRot - 0.2f;
    }
}
