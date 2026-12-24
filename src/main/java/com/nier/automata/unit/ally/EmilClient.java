package com.nier.automata.unit.ally;

import static com.nier.automata.unit.ally.EmilUnit.*;

import com.nier.automata.client.AnimClip;
import com.nier.automata.client.AnimClip.Ease;
import com.nier.automata.unit.ally.Clips.Pose;
import java.util.HashMap;
import java.util.Map;
import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.client.model.geom.PartPose;
import net.minecraft.client.model.geom.builders.CubeListBuilder;
import net.minecraft.client.model.geom.builders.PartDefinition;
import net.minecraft.util.Mth;
import net.minecraft.world.entity.EntityType;
import net.minecraftforge.client.event.EntityRenderersEvent;

/**
 * Emil: original design - an oversized pale round head with two glowing slit eyes, small cloaked body seated on a
 * two-wheeled merchant cart. Form 1 drops the cart, hovers and circles a ring of small orbiting heads.
 */
public final class EmilClient {
    static final String ID = "ally_emil";

    /** Shared by Emil (cart) and Emil Hacked builds. */
    static PartDefinition emilHead(PartDefinition torso, float y) {
        PartDefinition head = torso.addOrReplaceChild("head", CubeListBuilder.create().texOffs(0, 0).addBox(-6, -12, -6, 12, 12, 12), PartPose.offset(0, y, 0));
        head.addOrReplaceChild("eyes", CubeListBuilder.create().texOffs(48, 0).addBox(-4.5f, -7, -6.4f, 3, 1, 1).texOffs(48, 0).addBox(1.5f, -7, -6.4f, 3, 1, 1), PartPose.ZERO);
        return head;
    }

    static Map<Integer, AnimClip> clips() {
        Pose brace = Clips.P().r("rightArm", -1.4f, 0, 0.5f).r("leftArm", -1.4f, 0, -0.5f).r("head", -0.15f, 0, 0).r("torso", -0.1f, 0, 0);
        Pose open = Clips.P().r("rightArm", -2.4f, 0, 1.2f).r("leftArm", -2.4f, 0, -1.2f).r("head", -0.3f, 0, 0).r("torso", -0.25f, 0, 0);
        Pose stare = Clips.P().r("head", 0.15f, 0, 0).r("torso", 0.2f, 0, 0).r("rightArm", -0.4f, 0, 0.3f).r("leftArm", -0.4f, 0, -0.3f).p("body", 0, 0, -1);
        Pose stareCharge = stare.with(Clips.P().r("head", -0.15f, 0, 0).p("body", 0, 1, 1).r("torso", -0.1f, 0, 0));
        Pose wheelie = Clips.P().r("cart", -0.6f, 0, 0).p("cart", 0, -2, 2).p("body", 0, -2, 3).r("torso", -0.5f, 0, 0).r("rightArm", -1.8f, 0, 0.2f).r("leftArm", -1.8f, 0, -0.2f).r("head", -0.2f, 0, 0);
        Pose ram = Clips.P().r("cart", 0.1f, 0, 0).p("body", 0, 0, -1).r("torso", 0.4f, 0, 0).r("head", 0.3f, 0, 0).r("rightArm", -0.6f, 0, 0.6f).r("leftArm", -0.6f, 0, -0.6f);
        Pose stoppie = Clips.P().r("cart", 0.5f, 0, 0).p("cart", 0, -2, -2).p("body", 0, -1, -2).r("torso", 0.4f, 0, 0).r("rightArm", -1.5f, 0, 1.3f).r("leftArm", -1.5f, 0, -1.3f);

        Map<Integer, AnimClip> c = new HashMap<>();
        Clips.Seq fire = Clips.seq(40).key(6, brace);
        for (int t = 10; t <= 34; t += 4) fire.key(t, open.with(Clips.P().r("head", -0.3f, t * 0.45f % 1f - 0.5f, 0)), Ease.OUT).key(t + 2, open);
        c.put(FIRE, fire.build());
        Clips.Seq laser = Clips.seq(60).key(6, stareCharge).key(20, stareCharge.with(Clips.P().p("body", 0, 1.5f, 1.5f)));
        for (int t = 22; t <= 52; t += 4) laser.key(t, stare.with(Clips.P().p("body", 0, 0, -1.4f)), Ease.OUT).key(t + 2, stare);
        c.put(LASER, laser.build());
        c.put(LASER720, Clips.seq(70).key(8, stareCharge).key(18, stareCharge).key(20, stare.with(Clips.P().r("rightArm", -1.5f, 0, 1.4f).r("leftArm", -1.5f, 0, -1.4f)), Ease.OUT)
                .key(60, stare.with(Clips.P().r("rightArm", -1.5f, 0, 1.4f).r("leftArm", -1.5f, 0, -1.4f))).build());
        c.put(WHEELIE, Clips.seq(30).key(8, wheelie).key(11, wheelie.with(Clips.P().r("cart", -0.75f, 0, 0))).key(14, ram, Ease.OUT).key(22, ram).build());
        Clips.Seq stop = Clips.seq(40).key(6, stoppie);
        for (int i = 0; i <= 12; i++) stop.key(8 + i * 2, stoppie.with(Clips.P().r("cart", i % 2 == 0 ? 0.55f : 0.4f, 0, i % 2 == 0 ? 0.1f : -0.1f)), Ease.LINEAR);
        c.put(STOPPIE, stop.key(36, stoppie).build());
        c.put(JUDGEMENT, Clips.seq(100).key(10, brace).key(30, open.with(Clips.P().p("body", 0, -3, 0))).key(60, open.with(Clips.P().p("body", 0, -5, 0).r("head", -0.5f, 0, 0)))
                .key(82, open.with(Clips.P().p("body", 0, -6, 0).r("head", -0.6f, 0, 0))).key(85, Clips.P().r("rightArm", -1.0f, 0, 2.2f).r("leftArm", -1.0f, 0, -2.2f).p("body", 0, 2, 0).r("head", 0.3f, 0, 0), Ease.OUT)
                .key(92, brace).build());
        c.put(CARPET, Clips.seq(60).key(8, brace).key(18, open.with(Clips.P().p("body", 0, -6, 0))).key(50, open.with(Clips.P().p("body", 0, -7, 0))).build());
        c.put(SPREAD, Clips.seq(30).key(8, brace).key(12, open, Ease.OUT).key(16, brace).key(20, open, Ease.OUT).key(25, open).build());
        Clips.Seq eyes = Clips.seq(56).key(8, stareCharge).key(18, stareCharge);
        for (int t = 20; t <= 50; t += 6) eyes.key(t, stare.with(Clips.P().r("head", 0.15f, Mth.sin(t * 0.4f) * 0.25f, 0)));
        c.put(EYES, eyes.build());
        c.put(RISE, Clips.seq(40).key(8, brace).key(30, open.with(Clips.P().p("body", 0, -4, 0)), Ease.OUT).key(36, open).build());
        return c;
    }

    static class Model extends AllyClient.Model<EmilUnit> {
        Model(ModelPart r) { super(r, clips()); }
        @Override protected void idle(EmilUnit e, float ls, float la, float age, float yaw, float pitch) {
            super.idle(e, ls, la, age, yaw, pitch);
            b("rightLeg").xRot = -1.4f; b("leftLeg").xRot = -1.4f;   // stay seated
            boolean hover = e.hovering();
            b("cart").visible = !hover; b("ring").visible = hover;
            b("wheels").xRot = -ls * 1.5f; if (b("wheelsB") != null) b("wheelsB").xRot = -ls * 1.5f;
            b("ring").yRot = age * 0.08f;
            if (hover) { b("body").y += -4 + Mth.sin(age * 0.1f) * 1.5f; b("ring").y += Mth.sin(age * 0.1f) * 1.5f; }
        }
    }

    public static void renderers(EntityRenderersEvent.RegisterRenderers e, EntityType<EmilUnit> t) {
        AllyClient.renderer(e, t, ID, 0.7f, u -> AllyClient.tex(ID), Model::new);
    }
}
