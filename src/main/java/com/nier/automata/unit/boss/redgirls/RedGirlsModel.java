package com.nier.automata.unit.boss.redgirls;

import com.mojang.blaze3d.vertex.VertexConsumer;
import com.mojang.blaze3d.vertex.PoseStack;
import com.nier.automata.client.Meshes;
import static com.nier.automata.unit.boss.redgirls.RedGirlsUnit.*;

import com.nier.automata.client.AnimClip;
import com.nier.automata.client.AnimClip.Ease;
import com.nier.automata.client.NierModel;
import com.nier.automata.unit.boss.BossClient;
import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.util.Mth;
import net.minecraftforge.client.event.EntityRenderersEvent;

/** Two girls in red dresses (the main body, hand in hand) or a single one (copies), drawn as projections with a bright outline; form 1 = black-red network texture. */
public class RedGirlsModel extends NierModel<RedGirlsUnit> {
    static final ResourceLocation TEX = BossClient.tex("boss_red_girls"), TEX_NET = BossClient.tex("boss_red_girls_network");

    public static void renderers(EntityRenderersEvent.RegisterRenderers e, RedGirlsModule m) {
        e.registerEntityRenderer(m.type.get(), ctx -> BossClient.projected(ctx, (RedGirlsUnit u) -> 1.3f * u.size(), (RedGirlsUnit u) -> u.getForm() == 1 ? TEX_NET : TEX, new RedGirlsModel(Meshes.bake("boss_red_girls"))));
    }

    private float alpha = 1;

    public RedGirlsModel(ModelPart root) {
        super(root);

        // shiver apart: ghost images slide out of both girls while they throw their heads back
        AnimClip rp = AnimClip.of(44), fr = AnimClip.of(70), du = AnimClip.of(40);
        for (String s : new String[]{"A", "B"}) {
            float side = s.equals("A") ? 1 : -1;
            var g = rp.bone("girl" + s).pos(0, 0, 0, 0).pos(8, 0, -2, 0).pos(16, side * -2, -5, 0).rot(0, 0, 0, 0).rot(16, -0.25f, 0, 0).rot(36, -0.25f, 0, 0).rot(44, 0, 0, 0).scale(0, 1, 1, 1);
            for (int i = 0; i < 5; i++) g.pos(18 + i * 4, side * (i % 2 == 0 ? 3 : -3), -5, 0, Ease.OUT).scale(17 + i * 4, 1, 1, 1).scale(18 + i * 4, 1.5f, 0.94f, 0.7f).scale(20 + i * 4, 1, 1, 1);
            g.pos(44, 0, 0, 0)
              .bone("head" + s).rot(0, 0, 0, 0).rot(16, -0.45f, 0, 0).rot(36, -0.45f, 0, 0).rot(44, 0, 0, 0)
              .bone("armR" + s).rot(0, 0, 0, 0).rot(16, -0.3f, 0, 1.5f, Ease.OUT).rot(36, -0.3f, 0, 1.7f).rot(44, 0, 0, 0)
              .bone("armL" + s).rot(0, 0, 0, 0).rot(16, -0.3f, 0, -1.5f, Ease.OUT).rot(36, -0.3f, 0, -1.7f).rot(44, 0, 0, 0);
            // clutch the head, tremble, then thrust the other one away (50)
            var w = fr.bone("girl" + s).rot(0, 0, 0, 0).rot(14, 0.35f, 0, 0).pos(0, 0, 0, 0).pos(14, 0, 1, 0);
            for (int i = 18; i < 46; i += 4) w.rot(i, 0.35f, 0, (i % 8 == 2 ? 0.1f : -0.1f));
            w.rot(48, 0.1f, side * -1.2f, 0).rot(51, -0.2f, side * -1.57f, 0, Ease.OUT).rot(70, 0, side * -1.57f, 0).pos(46, 0, 1, 0).pos(51, side * -5, -2, 0, Ease.OUT).pos(70, side * -5, 0, 0)
              .bone("head" + s).rot(0, 0, 0, 0).rot(14, 0.5f, 0, 0).rot(46, 0.5f, 0, 0).rot(51, -0.3f, 0, 0).rot(70, 0, 0, 0)
              .bone("armR" + s).rot(0, 0, 0, 0).rot(14, -2.7f, 0, -0.5f).rot(46, -2.7f, 0, -0.5f).rot(51, -1.6f, 0, 0, Ease.OUT).rot(70, -0.6f, 0, 0)
              .bone("armL" + s).rot(0, 0, 0, 0).rot(14, -2.7f, 0, 0.5f).rot(46, -2.7f, 0, 0.5f).rot(51, -1.6f, 0, 0, Ease.OUT).rot(70, -0.6f, 0, 0);
            // face to face, striking in turn: alpha at 12, beta at 28
            int h = s.equals("A") ? 12 : 28, o = 40 - h; float q = side * -1.57f;
            du.bone("girl" + s).rot(0, 0, q, 0).rot(40, 0, q, 0).pos(0, side * -5, 0, 0).pos(h - 5, side * -7, -1, 0).pos(h, side * -1, 0, 0, Ease.OUT).pos(h + 5, side * -5, 0, 0).pos(40, side * -5, 0, 0)
              .bone("armR" + s).rot(0, -0.5f, 0, 0.2f).rot(h - 5, -2.8f, 0, 0.4f).rot(h, -0.9f, 0, -0.3f, Ease.OUT).rot(h + 6, -0.5f, 0, 0.2f).rot(40, -0.5f, 0, 0.2f)
              .bone("head" + s).rot(0, 0, 0, 0).rot(o - 1, 0, 0, 0).rot(o + 1, -0.5f, side * 0.5f, 0, Ease.OUT).rot(o + 7, 0, 0, 0).rot(40, 0, 0, 0);
        }
        clip(REPLICATE, rp); clip(FRACTURE, fr); clip(DUEL, du.blend(1));
        // a single copy: lifts both hands to the chest, then opens them as the spheres drift off (13)
        clip(SPHERES, AnimClip.of(30)
            .bone("girlA").rot(0, 0, 0, 0).rot(8, -0.15f, 0, 0).rot(13, 0.18f, 0, 0, Ease.OUT).rot(30, 0, 0, 0)
            .bone("headA").rot(0, 0, 0, 0).rot(8, 0.3f, 0, 0).rot(13, -0.15f, 0, 0).rot(30, 0, 0, 0)
            .bone("armRA").rot(0, 0, 0, 0).rot(8, -1.1f, -0.4f, 0).rot(13, -1.5f, 0.3f, 0.2f, Ease.OUT).rot(20, -1.4f, 0.4f, 0.3f).rot(30, 0, 0, 0)
            .bone("armLA").rot(0, 0, 0, 0).rot(8, -1.1f, 0.4f, 0).rot(13, -1.5f, -0.3f, -0.2f, Ease.OUT).rot(20, -1.4f, -0.4f, -0.3f).rot(30, 0, 0, 0).done());

        // A thrusts her arm (10), then B (18); each leans into her own shot while the other recoils
        clip(VOLLEY, AnimClip.of(30)
            .bone("girlA").rot(0, 0, 0, 0).rot(7, -0.2f, 0.3f, 0).rot(10, 0.25f, -0.1f, 0, Ease.OUT).rot(18, -0.1f, 0, 0).rot(30, 0, 0, 0).pos(0, 0, 0, 0).pos(10, 0, 0, -1.5f, Ease.OUT).pos(18, 0, 0, 0.5f).pos(30, 0, 0, 0)
            .bone("armRA").rot(0, 0, 0, 0).rot(7, -2.6f, 0, 0.3f).rot(10, -1.6f, 0.2f, 0, Ease.OUT).rot(16, -1.3f, 0, 0).rot(30, 0, 0, 0)
            .bone("armLA").rot(0, 0, 0, 0).rot(10, 0.4f, 0, -0.6f).rot(30, 0, 0, 0)
            .bone("headA").rot(0, 0, 0, 0).rot(7, -0.3f, 0, 0).rot(10, 0.1f, 0, 0).rot(30, 0, 0, 0)
            .bone("girlB").rot(0, 0, 0, 0).rot(10, -0.1f, 0, 0).rot(15, -0.2f, -0.3f, 0).rot(18, 0.25f, 0.1f, 0, Ease.OUT).rot(30, 0, 0, 0).pos(0, 0, 0, 0).pos(18, 0, 0, -1.5f, Ease.OUT).pos(30, 0, 0, 0)
            .bone("armLB").rot(0, 0, 0, 0).rot(15, -2.6f, 0, -0.3f).rot(18, -1.6f, -0.2f, 0, Ease.OUT).rot(24, -1.3f, 0, 0).rot(30, 0, 0, 0)
            .bone("armRB").rot(0, 0, 0, 0).rot(18, 0.4f, 0, 0.6f).rot(30, 0, 0, 0)
            .bone("headB").rot(0, 0, 0, 0).rot(15, -0.3f, 0, 0).rot(18, 0.1f, 0, 0).rot(30, 0, 0, 0).done());

        // both rise and spread their arms; heads thrown back (20..44)
        AnimClip lat = AnimClip.of(60);
        for (String s : new String[]{"A", "B"}) {
            float side = s.equals("A") ? 1 : -1;
            lat.bone("girl" + s).pos(0, 0, 0, 0).pos(18, side * -1, -5, 0).pos(44, side * -1, -5, 0).pos(60, 0, 0, 0).rot(0, 0, 0, 0).rot(18, -0.3f, 0, side * 0.15f).rot(44, -0.3f, 0, side * 0.15f).rot(60, 0, 0, 0)
               .bone("armR" + s).rot(0, 0, 0, 0).rot(18, -0.5f, 0, 2.2f).rot(44, -0.5f, 0, 2.2f).rot(60, 0, 0, 0)
               .bone("armL" + s).rot(0, 0, 0, 0).rot(18, -0.5f, 0, -2.2f).rot(44, -0.5f, 0, -2.2f).rot(60, 0, 0, 0)
               .bone("head" + s).rot(0, 0, 0, 0).rot(18, -0.5f, 0, 0).rot(44, -0.5f, 0, 0).rot(60, 0, 0, 0);
        }
        clip(LATTICE, lat);

        // both reach down, palms toward the floor (8), and wrench upward as the hands erupt (20)
        AnimClip hd = AnimClip.of(40);
        for (String s : new String[]{"A", "B"}) {
            hd.bone("girl" + s).rot(0, 0, 0, 0).rot(16, 0.6f, 0, 0).rot(20, -0.4f, 0, 0, Ease.OUT).rot(40, 0, 0, 0).pos(0, 0, 0, 0).pos(16, 0, 2, 0).pos(20, 0, -3, 0, Ease.OUT).pos(40, 0, 0, 0)
              .bone("armR" + s).rot(0, 0, 0, 0).rot(8, -0.6f, 0, 0.4f).rot(16, -0.3f, 0, 0.2f).rot(20, -2.9f, 0, -0.2f, Ease.OUT).rot(30, -2.8f, 0, -0.2f).rot(40, 0, 0, 0)
              .bone("armL" + s).rot(0, 0, 0, 0).rot(8, -0.6f, 0, -0.4f).rot(16, -0.3f, 0, -0.2f).rot(20, -2.9f, 0, 0.2f, Ease.OUT).rot(30, -2.8f, 0, 0.2f).rot(40, 0, 0, 0)
              .bone("head" + s).rot(0, 0, 0, 0).rot(16, 0.6f, 0, 0).rot(20, -0.5f, 0, 0).rot(40, 0, 0, 0);
        }
        clip(HANDS, hd);

        // fold together and vanish (6), A slashes (12), vanish again (18), B slashes (22)
        clip(BLINK, AnimClip.of(30).blend(2)
            .bone("girlA").pos(0, 0, 0, 0).pos(5, 4, 0, 0).pos(6, 0, 0, 0, Ease.SNAP).pos(9, 1, 0, 2).pos(12, -2, 0, -3, Ease.OUT).pos(17, 4, 0, 0).pos(18, 0, 0, 0, Ease.SNAP).pos(30, 0, 0, 0)
                .rot(0, 0, 0, 0).rot(9, 0, 0.8f, 0).rot(12, 0.2f, -0.9f, 0, Ease.OUT).rot(17, 0, 0, 0).rot(30, 0, 0, 0)
                .scale(0, 1, 1, 1).scale(5, 0.2f, 1.3f, 0.2f).scale(7, 1, 1, 1).scale(17, 0.2f, 1.3f, 0.2f).scale(19, 1, 1, 1)
            .bone("armRA").rot(0, 0, 0, 0).rot(9, -1.8f, 0.6f, 1.2f).rot(12, -1.4f, -0.6f, -0.8f, Ease.OUT).rot(16, -1.2f, -0.6f, -0.8f).rot(30, 0, 0, 0)
            .bone("girlB").pos(0, 0, 0, 0).pos(5, -4, 0, 0).pos(6, 0, 0, 0, Ease.SNAP).pos(17, -4, 0, 0).pos(18, 0, 0, 0, Ease.SNAP).pos(19, -1, 0, 2).pos(22, 2, 0, -3, Ease.OUT).pos(30, 0, 0, 0)
                .rot(0, 0, 0, 0).rot(19, 0, -0.8f, 0).rot(22, 0.2f, 0.9f, 0, Ease.OUT).rot(30, 0, 0, 0)
                .scale(0, 1, 1, 1).scale(5, 0.2f, 1.3f, 0.2f).scale(7, 1, 1, 1).scale(17, 0.2f, 1.3f, 0.2f).scale(19, 1, 1, 1)
            .bone("armLB").rot(0, 0, 0, 0).rot(19, -1.8f, -0.6f, -1.2f).rot(22, -1.4f, 0.6f, 0.8f, Ease.OUT).rot(26, -1.2f, 0.6f, 0.8f).rot(30, 0, 0, 0).done());

        // the twins orbit each other, merge at the centre, and burst apart (40)
        AnimClip mf = AnimClip.of(60);
        for (String s : new String[]{"A", "B"}) {
            float side = s.equals("A") ? 1 : -1;
            mf.bone("girl" + s).pos(0, 0, 0, 0).pos(10, side * 5, -2, side * 3).pos(20, 0, -4, side * -4).pos(30, side * 4, -6, 0).pos(38, side * 5, -6, 0).pos(41, side * -3, -3, 0, Ease.OUT).pos(60, 0, 0, 0)
              .rot(0, 0, 0, 0).rot(30, 0, side * 6.28f, 0).rot(38, -0.5f, side * 6.28f, 0).rot(41, 0.3f, side * 6.28f, side * 0.4f).rot(60, 0, side * 6.28f, 0)
              .bone("armR" + s).rot(0, 0, 0, 0).rot(30, -0.4f, 0, -0.6f).rot(41, -0.3f, 0, 2.4f, Ease.OUT).rot(60, 0, 0, 0)
              .bone("armL" + s).rot(0, 0, 0, 0).rot(30, -0.4f, 0, 0.6f).rot(41, -0.3f, 0, -2.4f, Ease.OUT).rot(60, 0, 0, 0);
        }
        clip(MANIFEST, mf);

        // twins drift apart and each drags a tendril across the field in opposite directions (16..40)
        AnimClip td = AnimClip.of(50)
            .bone("girlA").pos(0, 0, 0, 0).pos(14, 3, -2, 0).pos(40, 3, -2, 0).pos(50, 0, 0, 0).rot(0, 0, 0, 0).rot(14, 0, 1.2f, 0).rot(16, 0, 1.2f, 0).rot(40, 0, -1.2f, 0, Ease.LINEAR).rot(50, 0, 0, 0)
            .bone("armRA").rot(0, 0, 0, 0).rot(14, -1.6f, 0, 0).rot(40, -1.6f, 0, 0).rot(50, 0, 0, 0)
            .bone("girlB").pos(0, 0, 0, 0).pos(14, -3, -2, 0).pos(40, -3, -2, 0).pos(50, 0, 0, 0).rot(0, 0, 0, 0).rot(14, 0, -1.2f, 0).rot(16, 0, -1.2f, 0).rot(40, 0, 1.2f, 0, Ease.LINEAR).rot(50, 0, 0, 0)
            .bone("armLB").rot(0, 0, 0, 0).rot(14, -1.6f, 0, 0).rot(40, -1.6f, 0, 0).rot(50, 0, 0, 0)
            .bone("headA").rot(0, 0, 0, 0).rot(16, 0.2f, 0, 0).rot(40, 0.2f, 0, 0).rot(50, 0, 0, 0)
            .bone("headB").rot(0, 0, 0, 0).rot(16, 0.2f, 0, 0).rot(40, 0.2f, 0, 0).rot(50, 0, 0, 0).done();
        clip(TENDRILS, td);

        // hands joined overhead, then they clap downward (14)
        clip(CONVERGE, AnimClip.of(50)
            .bone("girlA").pos(0, 0, 0, 0).pos(10, 3, -3, 0).pos(14, 3, -1, 0, Ease.OUT).pos(40, 3, -1, 0).pos(50, 0, 0, 0).rot(0, 0, 0, 0).rot(10, 0, 0, -0.3f).rot(40, 0, 0, -0.3f).rot(50, 0, 0, 0)
            .bone("girlB").pos(0, 0, 0, 0).pos(10, -3, -3, 0).pos(14, -3, -1, 0, Ease.OUT).pos(40, -3, -1, 0).pos(50, 0, 0, 0).rot(0, 0, 0, 0).rot(10, 0, 0, 0.3f).rot(40, 0, 0, 0.3f).rot(50, 0, 0, 0)
            .bone("armLA").rot(0, 0, 0, 0).rot(10, -3.0f, 0, -0.6f).rot(14, -1.4f, 0, -0.9f, Ease.IN).rot(40, -1.4f, 0, -0.9f).rot(50, 0, 0, 0)
            .bone("armRB").rot(0, 0, 0, 0).rot(10, -3.0f, 0, 0.6f).rot(14, -1.4f, 0, 0.9f, Ease.IN).rot(40, -1.4f, 0, 0.9f).rot(50, 0, 0, 0).done());
    }

    @Override protected void idle(RedGirlsUnit e, float ls, float la, float age, float yaw, float pitch) {
        float hy = yaw * Mth.DEG_TO_RAD, hp = pitch * Mth.DEG_TO_RAD;
        for (String s : new String[]{"A", "B"}) {
            float ph = s.equals("A") ? 0 : 1.7f, side = s.equals("A") ? 1 : -1;
            bone("girl" + s).y += Mth.sin(age * 0.09f + ph) * 1.2f;
            bone("girl" + s).zRot = Mth.sin(age * 0.05f + ph) * 0.06f;
            bone("girl" + s).xRot = la * 0.4f;                      // lean into the glide
            bone("head" + s).yRot = hy + side * 0.15f; bone("head" + s).xRot = hp;
            bone("armR" + s).zRot = 0.15f + Mth.sin(age * 0.07f + ph) * 0.08f;
            bone("armL" + s).zRot = -0.15f - Mth.sin(age * 0.07f + ph) * 0.08f;
        }
        // twins hold hands at rest (inner arms reach toward each other)
        if (!e.isCopy() && e.getForm() < 2) { bone("armLA").zRot = -0.7f; bone("armRB").zRot = 0.7f; }
        alpha = e.isCopy() ? 0.88f * Math.min(1, age / 14f) * (1 - Math.min(1, e.deathTime / 6f)) : 1;
    }
    @Override protected void after(RedGirlsUnit e, float age) { if (e.isCopy()) { bone("girlB").visible = false; bone("girlA").x = 0; } }
    @Override public void renderToBuffer(PoseStack ps, VertexConsumer vc, int light, int overlay, float r, float g, float b, float a) {
        Meshes.rim = overlay >> 16 == 10;                    // white outline; the hit flash keeps priority
        try { super.renderToBuffer(ps, vc, light, overlay, r, g, b, a * alpha); } finally { Meshes.rim = false; }
    }
}
