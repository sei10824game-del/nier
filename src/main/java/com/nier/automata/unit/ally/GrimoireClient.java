package com.nier.automata.unit.ally;

import com.nier.automata.client.NierModel;
import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.util.Mth;
import net.minecraft.world.entity.EntityType;
import net.minecraftforge.client.event.EntityRenderersEvent;

/** Floating tome with a face plate; page flaps open like the Pod's fins. */
public final class GrimoireClient {
    static final String ID = "ally_grimoire";

    static class Model extends NierModel<GrimoireUnit> {
        Model(ModelPart r) {
            super(r);
            PodClient.clips().forEach(this::clip);
        }
        @Override protected void idle(GrimoireUnit e, float ls, float la, float age, float yaw, float pitch) {
            bone("body").y += Mth.sin(age * 0.12f) * 1.0f;
            bone("body").xRot += pitch * Mth.DEG_TO_RAD * 0.5f + la * 0.3f;
            bone("body").yRot += yaw * Mth.DEG_TO_RAD * 0.5f;
            bone("rightFin").zRot += 0.25f + Mth.sin(age * 0.2f) * 0.12f;
            bone("leftFin").zRot -= 0.25f + Mth.sin(age * 0.2f) * 0.12f;
            String[] k = {"weiss", "noir", "rubrum"};
            for (int i = 0; i < 3; i++) if (bone(k[i]) != null) bone(k[i]).visible = i == Mth.clamp(e.getForm(), 0, 2);
            bone("muzzle").visible = e.isCasting(); bone("muzzle").zRot = age * 0.15f;
        }
        /** The covers of the smooth book follow the old fin animation. */
        @Override protected void after(GrimoireUnit e, float age) {
            for (String k : new String[]{"weiss", "noir", "rubrum"}) if (bone(k + "F") != null) {
                bone(k + "F").zRot = bone("rightFin").zRot; bone(k + "B").zRot = bone("leftFin").zRot * 0.6f;
            }
        }
    }

    public static void renderers(EntityRenderersEvent.RegisterRenderers e, EntityType<GrimoireUnit> t) {
        AllyClient.renderer(e, t, ID, 0.3f, u -> AllyClient.tex(ID), Model::new);
    }
}
