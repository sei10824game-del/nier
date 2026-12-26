package com.nier.automata.unit.boss.eve;

import com.nier.automata.client.Meshes;
import static com.nier.automata.unit.boss.eve.EveUnit.*;

import com.nier.automata.client.AnimClip;
import com.nier.automata.client.AnimClip.Ease;
import com.nier.automata.client.NierModel;
import com.nier.automata.unit.boss.BossClient;
import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.util.Mth;
import net.minecraftforge.client.event.EntityRenderersEvent;

/** Original box design: heavy-set brawler, charcoal plating, oversized gauntlets and pauldrons; rage form glows red. */
public class EveModel extends NierModel<EveUnit> {
    static final ResourceLocation TEX = BossClient.tex("boss_eve"), TEX_RAGE = BossClient.tex("boss_eve_rage");

    public static void renderers(EntityRenderersEvent.RegisterRenderers e, EveModule m) {
        e.registerEntityRenderer(m.type.get(), ctx -> BossClient.scaled(ctx, 1.1f, (EveUnit u) -> u.getForm() == 1 ? TEX_RAGE : TEX, new EveModel(Meshes.bake("boss_eve"))));
    }

    public EveModel(ModelPart root) {
        super(root);

        // three-hit combo: right jab (8), left hook (15), overhead double hammer (24)
        // both hands thrown forward as the arms of light shoot out (12), heave the victim up (30), slam down (42)
        clip(ENERGY_ARMS, AnimClip.of(54)
            .bone("body").pos(0, 0, 0, 0).pos(11, 0, 1, 2).pos(13, 0, 1, -2, Ease.OUT).pos(30, 0, 0, 0).pos(38, 0, -1, 1).pos(42, 0, 3, -2, Ease.IN).pos(54, 0, 0, 0)
            .bone("torso").rot(0, 0, 0, 0).rot(11, -0.35f, 0, 0).rot(13, 0.35f, 0, 0, Ease.OUT).rot(20, 0.2f, 0, 0).rot(34, -0.4f, 0, 0).rot(38, -0.45f, 0, 0).rot(42, 0.7f, 0, 0, Ease.IN).rot(48, 0.6f, 0, 0).rot(54, 0, 0, 0)
            .bone("head").rot(0, 0, 0, 0).rot(13, -0.2f, 0, 0).rot(34, -0.2f, 0, 0).rot(42, -0.4f, 0, 0).rot(54, 0, 0, 0)
            .bone("rightArm").rot(0, 0, 0, 0).rot(11, 0.7f, 0, 0.5f).rot(13, -1.6f, 0.1f, 0.1f, Ease.OUT).rot(20, -1.5f, 0.1f, 0.1f).rot(34, -2.7f, 0, 0.2f).rot(38, -2.8f, 0, 0.2f).rot(42, -0.8f, 0, 0, Ease.IN).rot(54, 0, 0, 0)
            .bone("leftArm").rot(0, 0, 0, 0).rot(11, 0.7f, 0, -0.5f).rot(13, -1.6f, -0.1f, -0.1f, Ease.OUT).rot(20, -1.5f, -0.1f, -0.1f).rot(34, -2.7f, 0, -0.2f).rot(38, -2.8f, 0, -0.2f).rot(42, -0.8f, 0, 0, Ease.IN).rot(54, 0, 0, 0)
            .bone("rightLeg").rot(0, 0, 0, 0).rot(13, 0.5f, 0, 0).rot(42, 0.6f, 0, 0).rot(54, 0, 0, 0)
            .bone("leftLeg").rot(0, 0, 0, 0).rot(13, -0.6f, 0, 0).rot(42, -0.9f, 0, 0).rot(54, 0, 0, 0).done());

        // telekinesis: palms up while the scrap rises (6..30), then one cast of the hand per piece (32, 37, 42 ...)
        AnimClip sc = AnimClip.of(66);
        var sr = sc.bone("rightArm").rot(0, 0, 0, 0).rot(8, -0.9f, 0, 0.9f).rot(28, -2.4f, 0, 0.6f); var sl = sc.bone("leftArm").rot(0, 0, 0, 0).rot(8, -0.9f, 0, -0.9f).rot(28, -2.4f, 0, -0.6f);
        var st = sc.bone("torso").rot(0, 0, 0, 0).rot(28, -0.25f, 0, 0);
        for (int i = 0; i < 6; i++) { int g = 32 + i * 5; boolean r = i % 2 == 0; (r ? sr : sl).rot(g - 2, -2.7f, 0, r ? 0.4f : -0.4f).rot(g, -1.3f, r ? -0.3f : 0.3f, 0, Ease.OUT).rot(g + 4, -2.2f, 0, r ? 0.6f : -0.6f); st.rot(g, 0.2f, r ? -0.4f : 0.4f, 0, Ease.OUT); }
        sr.rot(66, 0, 0, 0); sl.rot(66, 0, 0, 0); st.rot(66, 0, 0, 0);
        sc.bone("body").pos(0, 0, 0, 0).pos(20, 0, -3, 0).pos(58, 0, -3, 0).pos(66, 0, 0, 0).bone("head").rot(0, 0, 0, 0).rot(20, 0.1f, 0, 0).rot(66, 0, 0, 0)
          .bone("rightLeg").rot(0, 0, 0, 0).rot(20, 0.15f, 0, 0.08f).rot(58, 0.15f, 0, 0.08f).rot(66, 0, 0, 0).bone("leftLeg").rot(0, 0, 0, 0).rot(20, -0.35f, 0, -0.05f).rot(58, -0.35f, 0, -0.05f).rot(66, 0, 0, 0);
        clip(SCRAP, sc);
        // on the floating slab: arms crossed high, casting every 9 ticks, then the plunge (108) and the impact
        AnimClip pf = AnimClip.of(134);
        var pr = pf.bone("rightArm").rot(0, 0, 0, 0).rot(14, -1.0f, 0, 1.4f); var pl = pf.bone("leftArm").rot(0, 0, 0, 0).rot(14, -1.0f, 0, -1.4f);
        for (int g = 34; g <= 97; g += 9) { boolean r = g % 2 == 0; (r ? pr : pl).rot(g - 3, -2.8f, 0, r ? 0.4f : -0.4f).rot(g, -1.2f, r ? -0.3f : 0.3f, 0, Ease.OUT).rot(g + 5, -1.4f, 0, r ? 0.9f : -0.9f); }
        pr.rot(108, -2.9f, 0, -0.2f).rot(116, -2.9f, 0, -0.2f).rot(119, -0.8f, 0, 0.1f, Ease.IN).rot(134, 0, 0, 0); pl.rot(108, -2.9f, 0, 0.2f).rot(116, -2.9f, 0, 0.2f).rot(119, -0.8f, 0, -0.1f, Ease.IN).rot(134, 0, 0, 0);
        pf.bone("torso").rot(0, 0, 0, 0).rot(30, 0.15f, 0, 0).rot(104, 0.15f, 0, 0).rot(110, -0.5f, 0, 0).rot(119, 0.9f, 0, 0, Ease.IN).rot(126, 0.8f, 0, 0).rot(134, 0, 0, 0)
          .bone("head").rot(0, 0, 0, 0).rot(30, 0.35f, 0, 0).rot(104, 0.35f, 0, 0).rot(119, -0.5f, 0, 0).rot(134, 0, 0, 0)
          .bone("rightLeg").rot(0, 0, 0, 0).rot(108, 0, 0, 0).rot(112, 0.4f, 0, 0).rot(119, -1.1f, 0, 0.2f).rot(126, -1.1f, 0, 0.2f).rot(134, 0, 0, 0).bone("leftLeg").rot(0, 0, 0, 0).rot(108, 0, 0, 0).rot(112, -0.5f, 0, 0).rot(119, 0.7f, 0, -0.2f).rot(126, 0.7f, 0, -0.2f).rot(134, 0, 0, 0)
          .bone("body").pos(0, 0, 0, 0).pos(116, 0, 0, 0).pos(119, 0, 5, -1, Ease.IN).pos(126, 0, 5, -1).pos(134, 0, 0, 0);
        clip(PLATFORM, pf);

        clip(FISTS, AnimClip.of(30)
            .bone("body").pos(0, 0, 0, 0).pos(6, 0, 1, 1).pos(8, 0, 1, -3, Ease.OUT).pos(13, 0, 1, 0).pos(15, 0, 1, -3, Ease.OUT).pos(21, 0, -1, 1).pos(24, 0, 3, -4, Ease.IN).pos(30, 0, 0, 0)
            .bone("torso").rot(0, 0, 0, 0).rot(6, 0, 0.6f, 0).rot(8, 0.2f, -0.5f, 0, Ease.OUT).rot(13, 0, -0.7f, 0).rot(15, 0.2f, 0.6f, 0, Ease.OUT)
                .rot(21, -0.5f, 0, 0).rot(24, 0.8f, 0, 0, Ease.IN).rot(27, 0.7f, 0, 0).rot(30, 0, 0, 0)
            .bone("head").rot(0, 0, 0, 0).rot(6, 0, -0.4f, 0).rot(8, 0.1f, 0.3f, 0).rot(15, 0.1f, -0.3f, 0).rot(21, -0.3f, 0, 0).rot(24, -0.5f, 0, 0).rot(30, 0, 0, 0)
            .bone("rightArm").rot(0, 0, 0, 0).rot(6, 0.5f, 0, 0.4f).rot(8, -1.7f, -0.2f, 0, Ease.OUT).rot(13, -0.3f, 0, 0.3f).rot(15, 0.3f, 0, 0.2f)
                .rot(21, -2.9f, 0, -0.4f).rot(24, -1.0f, 0, -0.2f, Ease.IN).rot(30, 0, 0, 0)
            .bone("leftArm").rot(0, 0, 0, 0).rot(8, 0.4f, 0, -0.3f).rot(13, -0.6f, 0.3f, -1.3f).rot(15, -1.6f, -0.9f, -0.4f, Ease.OUT)
                .rot(21, -2.9f, 0, 0.4f).rot(24, -1.0f, 0, 0.2f, Ease.IN).rot(30, 0, 0, 0)
            .bone("rightLeg").rot(0, 0, 0, 0).rot(8, 0.5f, 0, 0).rot(15, -0.4f, 0, 0).rot(24, -0.9f, 0, 0.2f).rot(30, 0, 0, 0)
            .bone("leftLeg").rot(0, 0, 0, 0).rot(8, -0.6f, 0, 0).rot(15, 0.5f, 0, 0).rot(24, 0.6f, 0, -0.2f).rot(30, 0, 0, 0).done());

        // hop (6), fists raised at apex, smash at 18
        clip(POUND, AnimClip.of(34)
            .bone("body").pos(0, 0, 0, 0).pos(5, 0, 3, 0).pos(12, 0, -2, 0).pos(18, 0, 5, -1, Ease.IN).pos(26, 0, 5, -1).pos(34, 0, 0, 0)
            .bone("torso").rot(0, 0, 0, 0).rot(5, 0.4f, 0, 0).rot(14, -0.6f, 0, 0).rot(18, 1.0f, 0, 0, Ease.IN).rot(26, 0.9f, 0, 0).rot(34, 0, 0, 0)
            .bone("head").rot(0, 0, 0, 0).rot(14, -0.5f, 0, 0).rot(18, -0.7f, 0, 0).rot(34, 0, 0, 0)
            .bone("rightArm").rot(0, 0, 0, 0).rot(5, 0.6f, 0, 0.5f).rot(14, -3.1f, 0, -0.2f).rot(18, -0.9f, 0, 0.1f, Ease.IN).rot(26, -0.9f, 0, 0.1f).rot(34, 0, 0, 0)
            .bone("leftArm").rot(0, 0, 0, 0).rot(5, 0.6f, 0, -0.5f).rot(14, -3.1f, 0, 0.2f).rot(18, -0.9f, 0, -0.1f, Ease.IN).rot(26, -0.9f, 0, -0.1f).rot(34, 0, 0, 0)
            .bone("rightLeg").rot(0, 0, 0, 0).rot(5, -0.8f, 0, 0).rot(12, 0.2f, 0, 0.2f).rot(18, -1.2f, 0, 0.3f).rot(26, -1.2f, 0, 0.3f).rot(34, 0, 0, 0)
            .bone("leftLeg").rot(0, 0, 0, 0).rot(5, -0.8f, 0, 0).rot(12, 0.2f, 0, -0.2f).rot(18, 0.8f, 0, -0.3f).rot(26, 0.8f, 0, -0.3f).rot(34, 0, 0, 0).done());

        // sprinting shoulder charge (8..20)
        clip(RUSH, AnimClip.of(30)
            .bone("body").pos(0, 0, 0, 0).pos(7, 0, 3, 2).pos(9, 0, 2, -1, Ease.OUT).pos(20, 0, 2, -1).pos(24, 0, 1, 1).pos(30, 0, 0, 0)
            .bone("torso").rot(0, 0, 0, 0).rot(7, 0.3f, 0.5f, 0).rot(9, 0.7f, -0.5f, 0, Ease.OUT).rot(20, 0.75f, -0.5f, 0).rot(24, -0.2f, 0, 0).rot(30, 0, 0, 0)
            .bone("head").rot(0, 0, 0, 0).rot(9, -0.6f, 0.4f, 0).rot(20, -0.6f, 0.4f, 0).rot(30, 0, 0, 0)
            .bone("rightArm").rot(0, 0, 0, 0).rot(7, 0.5f, 0, 0.4f).rot(9, -0.9f, 0.3f, 0.5f, Ease.OUT).rot(20, -0.9f, 0.3f, 0.5f).rot(30, 0, 0, 0)
            .bone("leftArm").rot(0, 0, 0, 0).rot(7, 0.8f, 0, -0.3f).rot(9, 0.9f, 0, -0.5f).rot(20, 0.9f, 0, -0.5f).rot(30, 0, 0, 0)
            .bone("rightLeg").rot(0, 0, 0, 0).rot(9, -1.0f, 0, 0).rot(11, 0.9f, 0, 0).rot(13, -1.0f, 0, 0).rot(15, 0.9f, 0, 0).rot(17, -1.0f, 0, 0).rot(19, 0.9f, 0, 0).rot(24, 0, 0, 0)
            .bone("leftLeg").rot(0, 0, 0, 0).rot(9, 0.9f, 0, 0).rot(11, -1.0f, 0, 0).rot(13, 0.9f, 0, 0).rot(15, -1.0f, 0, 0).rot(17, 0.9f, 0, 0).rot(19, -1.0f, 0, 0).rot(24, 0, 0, 0).done());

        // steel pipes whirl around the body (rods visible only during this skill)
        clip(PIPE_STORM, AnimClip.of(50)
            .bone("rods").rot(0, 0, 0, 0).rot(10, 0, 1.5f, 0, Ease.IN).rot(40, 0, 1.5f + 20f, 0, Ease.LINEAR).rot(50, 0, 24f, 0, Ease.OUT)
                .pos(0, 0, 0, 0).pos(10, 0, 2, 0).pos(25, 0, -2, 0).pos(40, 0, 2, 0).pos(50, 0, 0, 0)
            .bone("torso").rot(0, 0, 0, 0).rot(8, 0.2f, 0.8f, 0).rot(14, 0.2f, -0.8f, 0).rot(20, 0.2f, 0.8f, 0).rot(26, 0.2f, -0.8f, 0).rot(32, 0.2f, 0.8f, 0).rot(40, 0.2f, -0.8f, 0).rot(50, 0, 0, 0)
            .bone("rightArm").rot(0, 0, 0, 0).rot(8, -1.4f, 0, 1.3f).rot(40, -1.4f, 0, 1.3f).rot(50, 0, 0, 0)
            .bone("leftArm").rot(0, 0, 0, 0).rot(8, -1.4f, 0, -1.3f).rot(40, -1.4f, 0, -1.3f).rot(50, 0, 0, 0)
            .bone("rightFist").rot(0, 0, 0, 0).rot(8, 0, 0, 0).rot(10, 0, 3f, 0).rot(40, 0, 30f, 0, Ease.LINEAR).rot(50, 0, 31.4f, 0)
            .bone("head").rot(0, 0, 0, 0).rot(8, 0.2f, -0.6f, 0).rot(14, 0.2f, 0.6f, 0).rot(20, 0.2f, -0.6f, 0).rot(26, 0.2f, 0.6f, 0).rot(40, 0, 0, 0).rot(50, 0, 0, 0)
            .bone("rightLeg").rot(0, 0, 0, 0).rot(8, -0.4f, 0, 0.3f).rot(40, -0.4f, 0, 0.3f).rot(50, 0, 0, 0)
            .bone("leftLeg").rot(0, 0, 0, 0).rot(8, 0.4f, 0, -0.3f).rot(40, 0.4f, 0, -0.3f).rot(50, 0, 0, 0).done());

        // crouch (0-8), launch (8), tuck in air, dive (26), impact (29)
        clip(LEAP, AnimClip.of(40)
            .bone("body").pos(0, 0, 0, 0).pos(7, 0, 4, 0).pos(9, 0, -1, 0, Ease.OUT).pos(26, 0, 0, 0).pos(29, 0, 5, -1, Ease.IN).pos(36, 0, 5, -1).pos(40, 0, 0, 0)
            .bone("torso").rot(0, 0, 0, 0).rot(7, 0.7f, 0, 0).rot(10, -0.4f, 0, 0).rot(18, 0.6f, 0, 0).rot(26, -0.6f, 0, 0).rot(29, 1.1f, 0, 0, Ease.IN).rot(36, 1.0f, 0, 0).rot(40, 0, 0, 0)
            .bone("head").rot(0, 0, 0, 0).rot(7, -0.4f, 0, 0).rot(18, -0.3f, 0, 0).rot(29, -0.8f, 0, 0).rot(40, 0, 0, 0)
            .bone("rightArm").rot(0, 0, 0, 0).rot(7, 0.9f, 0, 0.3f).rot(10, -3.0f, 0, 0.2f).rot(18, -1.5f, 0, 0.9f).rot(26, -3.1f, 0, -0.3f).rot(29, -0.6f, 0, 0.2f, Ease.IN).rot(40, 0, 0, 0)
            .bone("leftArm").rot(0, 0, 0, 0).rot(7, 0.9f, 0, -0.3f).rot(10, -3.0f, 0, -0.2f).rot(18, -1.5f, 0, -0.9f).rot(26, -3.1f, 0, 0.3f).rot(29, -0.6f, 0, -0.2f, Ease.IN).rot(40, 0, 0, 0)
            .bone("rightLeg").rot(0, 0, 0, 0).rot(7, -1.2f, 0, 0).rot(10, 0.5f, 0, 0).rot(18, -1.4f, 0, 0).rot(29, -1.3f, 0, 0.3f).rot(36, -1.3f, 0, 0.3f).rot(40, 0, 0, 0)
            .bone("leftLeg").rot(0, 0, 0, 0).rot(7, -1.2f, 0, 0).rot(10, 0.5f, 0, 0).rot(18, -1.4f, 0, 0).rot(29, 0.9f, 0, -0.3f).rot(36, 0.9f, 0, -0.3f).rot(40, 0, 0, 0).done());

        // hunch and tremble, roar (10), burst open (30)
        clip(RAGE, AnimClip.of(50)
            .bone("body").pos(0, 0, 0, 0).pos(10, 0, 3, 0).pos(28, 0, 4, 0).pos(30, 0, -2, 0, Ease.OUT).pos(50, 0, 0, 0)
            .bone("torso").rot(0, 0, 0, 0).rot(10, 0.9f, 0, 0).rot(14, 0.85f, 0.1f, 0).rot(18, 0.9f, -0.1f, 0).rot(22, 0.85f, 0.1f, 0).rot(28, 0.95f, 0, 0).rot(31, -0.5f, 0, 0, Ease.OUT).rot(50, 0, 0, 0)
            .bone("head").rot(0, 0, 0, 0).rot(10, -0.3f, 0, 0).rot(28, 0.3f, 0, 0).rot(31, -0.8f, 0, 0).rot(50, 0, 0, 0)
            .bone("rightArm").rot(0, 0, 0, 0).rot(10, -0.4f, 0, -0.6f).rot(28, -0.6f, 0, -0.7f).rot(31, -0.3f, 0, 1.6f, Ease.OUT).rot(40, -0.2f, 0, 1.5f).rot(50, 0, 0, 0)
            .bone("leftArm").rot(0, 0, 0, 0).rot(10, -0.4f, 0, 0.6f).rot(28, -0.6f, 0, 0.7f).rot(31, -0.3f, 0, -1.6f, Ease.OUT).rot(40, -0.2f, 0, -1.5f).rot(50, 0, 0, 0)
            .bone("rightLeg").rot(0, 0, 0, 0).rot(10, -0.6f, 0, 0.2f).rot(28, -0.7f, 0, 0.2f).rot(31, 0, 0, 0.4f).rot(50, 0, 0, 0)
            .bone("leftLeg").rot(0, 0, 0, 0).rot(10, 0.4f, 0, -0.2f).rot(28, 0.4f, 0, -0.2f).rot(31, 0, 0, -0.4f).rot(50, 0, 0, 0).done());

        // alternating palm thrusts per ring (12/20/28/36 -> fires at k%8==4)
        AnimClip bar = AnimClip.of(44);
        AnimClip.Bone ra = bar.bone("rightArm").rot(0, 0, 0, 0), la = bar.bone("leftArm").rot(0, 0, 0, 0), to = bar.bone("torso").rot(0, 0, 0, 0);
        for (int i = 0; i < 4; i++) {
            int f = 12 + i * 8; boolean r = i % 2 == 0;
            to.rot(f - 3, 0, r ? 0.6f : -0.6f, 0).rot(f, 0.15f, r ? -0.4f : 0.4f, 0, Ease.OUT);
            (r ? ra : la).rot(f - 3, 0.4f, 0, r ? 0.6f : -0.6f).rot(f, -1.6f, 0, 0, Ease.OUT).rot(f + 4, -1.0f, 0, 0);
            (r ? la : ra).rot(f, -0.5f, 0, r ? -0.5f : 0.5f);
        }
        ra.rot(44, 0, 0, 0); la.rot(44, 0, 0, 0); to.rot(44, 0, 0, 0);
        bar.bone("rightLeg").rot(0, 0, 0, 0).rot(8, -0.5f, 0, 0.2f).rot(38, -0.5f, 0, 0.2f).rot(44, 0, 0, 0)
           .bone("leftLeg").rot(0, 0, 0, 0).rot(8, 0.4f, 0, -0.2f).rot(38, 0.4f, 0, -0.2f).rot(44, 0, 0, 0)
           .bone("body").pos(0, 0, 0, 0).pos(8, 0, 2, 0).pos(38, 0, 2, 0).pos(44, 0, 0, 0);
        clip(BARRAGE, bar);

        // arms spread, beams spin out of the body (14..44): whole torso turns with them
        clip(CHAIN_BEAMS, AnimClip.of(50)
            .bone("body").pos(0, 0, 0, 0).pos(12, 0, -3, 0).pos(44, 0, -3, 0).pos(50, 0, 0, 0)
            .bone("torso").rot(0, 0, 0, 0).rot(12, -0.5f, 0, 0).rot(14, -0.2f, 0, 0).rot(44, -0.2f, -2.7f, 0, Ease.LINEAR).rot(50, 0, -3.14f, 0)
            .bone("head").rot(0, 0, 0, 0).rot(12, -0.7f, 0, 0).rot(44, -0.4f, 0, 0).rot(50, 0, 0, 0)
            .bone("rightArm").rot(0, 0, 0, 0).rot(12, -0.2f, 0, 2.6f).rot(14, 0, 0, 1.6f, Ease.OUT).rot(44, 0, 0, 1.6f).rot(50, 0, 0, 0)
            .bone("leftArm").rot(0, 0, 0, 0).rot(12, -0.2f, 0, -2.6f).rot(14, 0, 0, -1.6f, Ease.OUT).rot(44, 0, 0, -1.6f).rot(50, 0, 0, 0)
            .bone("rightLeg").rot(0, 0, 0, 0).rot(14, 0.2f, 0, 0.3f).rot(44, 0.2f, 0, 0.3f).rot(50, 0, 0, 0)
            .bone("leftLeg").rot(0, 0, 0, 0).rot(14, 0.2f, 0, -0.3f).rot(44, 0.2f, 0, -0.3f).rot(50, 0, 0, 0).done());
    }

    @Override protected void idle(EveUnit e, float ls, float la, float age, float yaw, float pitch) {
        bone("rods").visible = e.getSkillId() == PIPE_STORM;
        bone("head").yRot = yaw * Mth.DEG_TO_RAD; bone("head").xRot = pitch * Mth.DEG_TO_RAD;
        float s = Mth.cos(ls * 0.6662f) * la, br = Mth.sin(age * 0.1f);
        bone("rightLeg").xRot = s * 1.1f; bone("leftLeg").xRot = -s * 1.1f;
        bone("rightArm").xRot = -s * 0.7f - 0.2f; bone("leftArm").xRot = s * 0.7f - 0.2f;
        bone("rightArm").zRot = 0.25f + br * 0.04f; bone("leftArm").zRot = -0.25f - br * 0.04f;
        bone("torso").xRot = 0.15f + la * 0.2f + br * 0.02f;
        bone("body").y += Math.abs(s) * 1.0f;
        if (e.getForm() == 1) { bone("torso").xRot += 0.15f; bone("rightArm").zRot += 0.1f; bone("leftArm").zRot -= 0.1f;
            bone("torso").yRot = Mth.sin(age * 0.6f) * 0.03f; }
    }
}
