package com.nier.automata.unit.machine.client;

import static com.nier.automata.client.AnimClip.Ease.*;
import static com.nier.automata.unit.machine.MonsterUnit.*;

import com.nier.automata.client.AnimClip;
import com.nier.automata.unit.machine.MachineUnit;
import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.util.Mth;

/** Hunched predator: jaw hinge, clawed arms, digitigrade legs. */
public class MonsterModel extends MachineModel {
    public MonsterModel(ModelPart root) {
        super(root);

        // Crushing Bite: rear back + jaw wide 0-11, lunge and snap at 14, shake
        clip(BITE, AnimClip.of(30).blend(3)
            .bone("body").rot(0, 0, 0, 0).rot(10, -0.35f, 0, 0).rot(14, 0.4f, 0, 0, OUT).rot(20, 0.2f, 0.2f, 0).rot(30, 0, 0, 0)
                .pos(0, 0, 0, 0).pos(10, 0, 1, 2).pos(14, 0, 2, -4, OUT).pos(30, 0, 0, 0)
            .bone("head").rot(0, 0, 0, 0).rot(10, -0.5f, 0, 0).rot(14, 0.35f, 0, 0, OUT).rot(18, 0.2f, 0.4f, 0).rot(22, 0.2f, -0.4f, 0).rot(30, 0, 0, 0)
            .bone("jaw").rot(0, 0, 0, 0).rot(10, 0.9f, 0, 0).rot(14, 0, 0, 0, SNAP).rot(24, 0.1f, 0, 0).rot(30, 0, 0, 0)
            .bone("armR").rot(0, 0, 0, 0).rot(10, -0.8f, 0, 0).rot(14, 0.5f, 0, 0).rot(30, 0, 0, 0)
            .bone("armL").rot(0, 0, 0, 0).rot(10, -0.8f, 0, 0).rot(14, 0.5f, 0, 0).rot(30, 0, 0, 0).done());

        // Claw Rake: twist to the right then rake with the left (9) and right (17)
        clip(CLAWS, AnimClip.of(32).blend(3)
            .bone("body").rot(0, 0, 0, 0).rot(7, 0, 0.5f, 0).rot(9, 0, -0.6f, 0, OUT).rot(14, 0, -0.5f, 0).rot(17, 0, 0.6f, 0, OUT).rot(32, 0, 0, 0)
            .bone("armL").rot(0, 0, 0, 0).rot(7, -1.8f, 0, -0.4f).rot(9, -0.3f, 0, 0.5f, OUT).rot(14, -0.6f, 0, 0).rot(32, 0, 0, 0)
            .bone("armR").rot(0, 0, 0, 0).rot(13, -1.8f, 0, 0.4f).rot(17, -0.3f, 0, -0.5f, OUT).rot(32, 0, 0, 0)
            .bone("head").rot(0, 0, 0, 0).rot(7, 0, 0.3f, 0).rot(9, 0, -0.4f, 0).rot(17, 0, 0.4f, 0).rot(32, 0, 0, 0)
            .bone("jaw").rot(0, 0, 0, 0).rot(9, 0.5f, 0, 0).rot(17, 0.5f, 0, 0).rot(32, 0, 0, 0).done());

        // Pounce: crouch 0-11, leap 12, arms spread forward, land ~20
        clip(POUNCE, AnimClip.of(38).blend(3)
            .bone("body").rot(0, 0, 0, 0).rot(11, 0.5f, 0, 0).rot(13, -0.6f, 0, 0, OUT).rot(20, -0.3f, 0, 0).rot(24, 0.3f, 0, 0).rot(38, 0, 0, 0)
                .pos(0, 0, 0, 0).pos(11, 0, 3, 1).pos(38, 0, 0, 0)
            .bone("legR").rot(0, 0, 0, 0).rot(11, -0.9f, 0, 0).rot(13, 0.7f, 0, 0, OUT).rot(38, 0, 0, 0)
            .bone("legL").rot(0, 0, 0, 0).rot(11, -0.9f, 0, 0).rot(13, 0.7f, 0, 0, OUT).rot(38, 0, 0, 0)
            .bone("armR").rot(0, 0, 0, 0).rot(11, 0.6f, 0, 0).rot(13, -2.2f, 0, 0.3f, OUT).rot(24, -1.2f, 0, 0).rot(38, 0, 0, 0)
            .bone("armL").rot(0, 0, 0, 0).rot(11, 0.6f, 0, 0).rot(13, -2.2f, 0, -0.3f, OUT).rot(24, -1.2f, 0, 0).rot(38, 0, 0, 0)
            .bone("jaw").rot(0, 0, 0, 0).rot(13, 0.8f, 0, 0).rot(22, 0, 0, 0, SNAP).rot(38, 0, 0, 0).done());

        // Monster Type Atomic Breath (24): head drawn back while the throat charges (0-21), jaws torn open, braced on all fours (22..60)
        clip(24, AnimClip.of(72).blend(4)
            .bone("head").rot(0, 0, 0, 0).rot(18, -0.75f, 0, 0).rot(22, 0.1f, 0, 0, OUT).rot(60, 0.1f, 0, 0).rot(72, 0, 0, 0)
            .bone("jaw").rot(0, 0, 0, 0).rot(18, 0.25f, 0, 0).rot(22, 1.0f, 0, 0, OUT).rot(60, 0.95f, 0, 0).rot(64, 0, 0, 0).rot(72, 0, 0, 0)
            .bone("body").rot(0, 0, 0, 0).rot(18, -0.2f, 0, 0).rot(22, 0.12f, 0, 0, OUT).rot(60, 0.12f, 0, 0).rot(72, 0, 0, 0).pos(0, 0, 0, 0).pos(18, 0, 0, 2).pos(22, 0, 1, 1, OUT).pos(60, 0, 1, 1.5f).pos(72, 0, 0, 0)
            .bone("armR").rot(0, 0, 0, 0).rot(22, -0.3f, 0, 0.2f).rot(60, -0.3f, 0, 0.2f).rot(72, 0, 0, 0).bone("armL").rot(0, 0, 0, 0).rot(22, -0.3f, 0, -0.2f).rot(60, -0.3f, 0, -0.2f).rot(72, 0, 0, 0).done());
        // Monster Type Orb Spray (25): snapping jaws, one round every 3 ticks
        AnimClip os = AnimClip.of(40).blend(3); AnimClip.Bone oj = os.bone("jaw").rot(0, 0, 0, 0).rot(10, 0.7f, 0, 0), oh = os.bone("head").rot(0, 0, 0, 0).rot(10, -0.25f, 0, 0);
        for (int f = 12; f <= 30; f += 3) { oj.rot(f, 0.9f, 0, 0, OUT).rot(f + 2, 0.45f, 0, 0); oh.rot(f, -0.12f, f % 2 == 0 ? 0.12f : -0.12f, 0, OUT).rot(f + 2, 0, 0, 0); }
        oj.rot(40, 0, 0, 0); oh.rot(40, 0, 0, 0); clip(25, os);
        // Hook Leg Shockwave (4, len46): arm raised 8-22 (telegraph), slam + stomp at 24
        clip(4, AnimClip.of(46).blend(3)
            .bone("armR").rot(0, 0, 0, 0).rot(8, -2.6f, 0, 0.3f).rot(22, -2.8f, 0, 0.3f).rot(24, 0.4f, 0, 0, OUT).rot(34, 0.2f, 0, 0).rot(46, 0, 0, 0)
            .bone("armL").rot(0, 0, 0, 0).rot(8, -2.2f, 0, -0.3f).rot(22, -2.4f, 0, -0.3f).rot(24, 0.4f, 0, 0, OUT).rot(34, 0.2f, 0, 0).rot(46, 0, 0, 0)
            .bone("body").rot(0, 0, 0, 0).rot(8, -0.4f, 0, 0).rot(22, -0.45f, 0, 0).rot(24, 0.5f, 0, 0, OUT).rot(34, 0.3f, 0, 0).rot(46, 0, 0, 0)
                .pos(0, 0, 0, 0).pos(22, 0, 1.5f, 1).pos(24, 0, -1, -2, OUT).pos(46, 0, 0, 0)
            .bone("legR").rot(0, 0, 0, 0).rot(22, -0.5f, 0, 0).rot(24, 0.5f, 0, 0, OUT).rot(46, 0, 0, 0)
            .bone("head").rot(0, 0, 0, 0).rot(8, -0.5f, 0, 0).rot(24, 0.4f, 0, 0, OUT).rot(46, 0, 0, 0)
            .bone("jaw").rot(0, 0, 0, 0).rot(8, 0.7f, 0, 0).rot(24, 0.2f, 0, 0).rot(46, 0, 0, 0).done());
        // Hook Orb Barrage (5, len40): shots at 10,14,..30
        clip(5, MachineClips.volley(40, 8, 10, 30, 4, false, "armR", "armL", "body", "head", -1.5f));
        // Jack Ground Punch (20, len44): fist raised 0-20, slam 22
        clip(20, AnimClip.of(44).blend(3)
            .bone("armR").rot(0, 0, 0, 0).rot(18, -2.9f, 0, 0.2f).rot(21, -2.9f, 0, 0.2f).rot(22, 0.6f, 0, 0, OUT).rot(32, 0.5f, 0, 0).rot(44, 0, 0, 0)
            .bone("armL").rot(0, 0, 0, 0).rot(18, -1.2f, 0, -0.4f).rot(22, -0.2f, 0, 0).rot(44, 0, 0, 0)
            .bone("body").rot(0, 0, 0, 0).rot(18, -0.5f, 0, 0).rot(22, 0.6f, 0, 0, OUT).rot(32, 0.5f, 0, 0).rot(44, 0, 0, 0)
                .pos(0, 0, 0, 0).pos(20, 0, 2, 1).pos(22, 0, -1.5f, -3, OUT).pos(44, 0, 0, 0)
            .bone("head").rot(0, 0, 0, 0).rot(18, -0.4f, 0, 0).rot(22, 0.4f, 0, 0, OUT).rot(44, 0, 0, 0).done());
        // Jack Chained Dark Orbs (21, len46): flicks at 12,15,..30
        clip(21, MachineClips.volley(46, 10, 12, 30, 3, false, "armR", "armL", "body", "head", -1.2f));
        // Mourning Mother songs: head up, jaw open, arms spread, swaying
        clip(22, AnimClip.of(60).blend(4)
            .bone("head").rot(0, 0, 0, 0).rot(12, -0.6f, 0, 0).rot(20, -0.7f, 0.2f, 0).rot(32, -0.7f, -0.2f, 0).rot(44, -0.7f, 0.2f, 0).rot(54, -0.5f, 0, 0).rot(60, 0, 0, 0)
            .bone("jaw").rot(0, 0, 0, 0).rot(12, 0.9f, 0, 0).rot(54, 0.9f, 0, 0).rot(60, 0, 0, 0)
            .bone("armR").rot(0, 0, 0, 0).rot(14, -1.0f, 0, 1.3f).rot(24, -1.2f, 0, 1.0f).rot(34, -1.0f, 0, 1.3f).rot(44, -1.2f, 0, 1.0f).rot(54, -1.0f, 0, 1.2f).rot(60, 0, 0, 0)
            .bone("armL").rot(0, 0, 0, 0).rot(14, -1.0f, 0, -1.3f).rot(24, -1.2f, 0, -1.0f).rot(34, -1.0f, 0, -1.3f).rot(44, -1.2f, 0, -1.0f).rot(54, -1.0f, 0, -1.2f).rot(60, 0, 0, 0)
            .bone("body").rot(0, 0, 0, 0).rot(14, -0.25f, 0, 0).rot(54, -0.25f, 0, 0).rot(60, 0, 0, 0).done());
        clip(23, AnimClip.of(50).blend(4)
            .bone("head").rot(0, 0, 0, 0).rot(10, -0.6f, 0, 0).rot(14, -0.8f, 0, 0, OUT).rot(26, -0.6f, 0, 0).rot(38, -0.8f, 0, 0, OUT).rot(44, -0.4f, 0, 0).rot(50, 0, 0, 0)
            .bone("jaw").rot(0, 0, 0, 0).rot(10, 0.8f, 0, 0).rot(44, 0.8f, 0, 0).rot(50, 0, 0, 0)
            .bone("armR").rot(0, 0, 0, 0).rot(10, -2.4f, 0, 0.5f).rot(14, -2.7f, 0, 0.5f, OUT).rot(38, -2.7f, 0, 0.5f, OUT).rot(44, -2.2f, 0, 0.4f).rot(50, 0, 0, 0)
            .bone("armL").rot(0, 0, 0, 0).rot(10, -2.4f, 0, -0.5f).rot(14, -2.7f, 0, -0.5f, OUT).rot(38, -2.7f, 0, -0.5f, OUT).rot(44, -2.2f, 0, -0.4f).rot(50, 0, 0, 0)
            .bone("body").rot(0, 0, 0, 0).rot(10, -0.3f, 0, 0).rot(44, -0.3f, 0, 0).rot(50, 0, 0, 0).done());
    }

    @Override protected void idle(MachineUnit e, float ls, float la, float age, float headYaw, float headPitch) {
        float c = ls * 0.8f;
        bone("legR").xRot = Mth.cos(c) * 0.7f * la; bone("legL").xRot = Mth.cos(c + Mth.PI) * 0.7f * la;
        bone("armR").xRot = Mth.cos(c + Mth.PI) * 0.4f * la; bone("armL").xRot = Mth.cos(c) * 0.4f * la;
        bone("head").yRot = headYaw * Mth.DEG_TO_RAD * 0.8f; bone("head").xRot = headPitch * Mth.DEG_TO_RAD * 0.8f + Mth.sin(age * 0.1f) * 0.04f;
        bone("jaw").xRot = (Mth.sin(age * 0.08f) * 0.5f + 0.5f) * 0.12f;
        bone("body").y += Mth.sin(age * 0.12f) * 0.25f;
    }
}
