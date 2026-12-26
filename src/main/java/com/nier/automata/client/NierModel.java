package com.nier.automata.client;

import com.mojang.blaze3d.vertex.PoseStack;
import com.mojang.blaze3d.vertex.VertexConsumer;
import com.nier.automata.core.NierUnit;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import net.minecraft.client.model.EntityModel;
import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.client.renderer.texture.OverlayTexture;
import net.minecraft.util.Mth;

/**
 * Base model. Bones are found BY NAME (names must be unique) so clips and idle code address them as "rightArm" etc.
 * Subclass: implement idle(), and call clip(skillId, AnimClip) in the constructor for every Skill.
 * On top of idle + clip this class adds, for bones that exist in the mesh: spine twist (chest), bending elbows and knees with feet kept on
 * the ground, hit flinch, and spring physics for hair, skirts, ribbons (see {@link Physics}).
 */
public abstract class NierModel<T extends NierUnit> extends EntityModel<T> {
    protected final ModelPart root;
    protected final Map<String, ModelPart> bones = new HashMap<>();
    protected final Map<String, float[]> rest = new HashMap<>(); // x,y,z,xr,yr,zr
    private final Map<Integer, AnimClip> clips = new HashMap<>();
    private final Meshes.Rig rig;
    private final Physics physics;
    private Map<String, Map<String, float[]>> stance;
    private final float legLen;

    protected NierModel(ModelPart root) {
        this.root = root; bones.put("root", root); rig = Meshes.of(root);
        if (rig != null) bones.putAll(rig.bones());
        bones.forEach((n, p) -> rest.put(n, new float[]{p.x, p.y, p.z, p.xRot, p.yRot, p.zRot}));
        physics = rig == null ? null : new Physics(rig, bones);
        legLen = rest.containsKey("rightShin") && rest.containsKey("rightFoot") ? rest.get("rightShin")[1] + rest.get("rightFoot")[1] : 0;
    }

    protected final void clip(int skillId, AnimClip c) { clips.put(skillId, c); }
    /** Bone by name; bones a mesh does not have become empty dummies, so shared animation code can address every variant. */
    public ModelPart bone(String n) { return bones.computeIfAbsent(n, k -> { rest.put(n, new float[6]); return new ModelPart(List.of(), Map.of()); }); }

    /** Idle / walk / look animation. Bones are already reset to rest. */
    protected abstract void idle(T e, float limbSwing, float limbSwingAmount, float age, float headYaw, float headPitch);
    /** Last touch after idle, clip and joints, before physics. */
    public final boolean hasClip(int skill) { return clips.containsKey(skill); }
    protected void after(T e, float age) {}
    /** Colour multiplier (rgb) of the emissive layer. */
    public float[] glowTint(T e, float age) {
        float k = 0.86f + 0.14f * Mth.sin(age * 0.12f) + (e.isCasting() ? 0.25f : 0f);
        return new float[]{k, k, k};
    }

    @Override public final void setupAnim(T e, float limbSwing, float limbSwingAmount, float age, float headYaw, float headPitch) {
        bones.forEach((n, p) -> { float[] r = rest.get(n); if (r == null) return;
            p.setPos(r[0], r[1], r[2]); p.xRot = r[3]; p.yRot = r[4]; p.zRot = r[5]; p.xScale = p.yScale = p.zScale = 1f; p.visible = true; });
        idle(e, limbSwing, limbSwingAmount, age, headYaw, headPitch);
        // shared life: breathing in the torso, relaxed arm sway when standing still
        float still = 1f - Math.min(1f, limbSwingAmount * 3f);
        ModelPart tor = bones.get("torso");
        if (tor != null) { tor.xRot += Math.sin(age * 0.09f) * 0.025f * still; tor.zRot += Math.sin(age * 0.045f) * 0.012f * still; }
        for (String a : new String[]{"rightArm", "leftArm"}) { ModelPart ar = bones.get(a); if (ar != null && e.getSkillId() == 0) ar.zRot += (a.equals("rightArm") ? 1 : -1) * (0.035f + Math.sin(age * 0.09f) * 0.02f) * still; }
        if (stance == null) stance = Stances.of(e);      // one model instance serves one entity type
        if (!stance.isEmpty()) Stances.apply(e, stance, bones, limbSwingAmount, age);
        AnimClip c = clips.get(e.getSkillId());
        float t = e.skillTime + (age - e.tickCount);
        if (c != null) c.apply(bones, rest, t);
        if (rig != null && legLen > 0) joints(e, c, t, limbSwing, limbSwingAmount, age);
        after(e, age);
        hitFlash = Mth.clamp((e.hurtTime - (age - e.tickCount) - 6) / 4f, 0, 1) * 0.5f / Math.max(1, e.getBbHeight() * 0.4f); dim = 1 - 0.6f * Mth.clamp((e.deathTime + age - e.tickCount) / 14f, 0, 1) * Math.min(1, e.deathTime);
        if (rig != null) {
            float hurt = e.hurtTime > 0 ? Mth.sin((e.hurtTime - (age - e.tickCount)) / 10f * Mth.PI) : 0;
            ModelPart ch = bones.getOrDefault("chest", tor);
            if (hurt > 0 && ch != null) { ch.xRot -= hurt * 0.22f; ModelPart hd = bones.get("head"); if (hd != null) hd.xRot += hurt * 0.3f; }
            physics.apply(e, age);
        }
        for (ModelPart p : bones.values()) if (p.xScale == 0 && p.yScale == 0) p.visible = false;   // swapped-out weapons cost nothing
    }

    /** Spine twist, elbows, two-bone legs that keep the feet planted. */
    private void joints(T e, AnimClip c, float t, float ls, float la, float age) {
        ModelPart torso = bones.get("torso"), chest = bones.get("chest");
        if (chest != null) {
            float tx = Mth.clamp(torso.xRot * 0.5f, -0.45f, 0.45f), ty = Mth.clamp(torso.yRot * 0.45f, -0.55f, 0.55f), tz = Mth.clamp(torso.zRot * 0.5f, -0.3f, 0.3f);
            torso.xRot -= tx; torso.yRot -= ty; torso.zRot -= tz; chest.xRot += tx; chest.yRot += ty; chest.zRot += tz;
        }
        float ph = ls * 0.6662f, run = Mth.clamp(la * 1.3f - 0.2f, 0, 1);
        for (int s = 0; s < 2; s++) {
            boolean right = s == 0; String side = right ? "right" : "left";
            ModelPart arm = bones.get(side + "Arm"), fore = bones.get(side + "Forearm");
            if (fore != null && (c == null || !c.touches(side + "Forearm"))) {
                float flex = 0.18f + 0.03f * Mth.sin(age * 0.09f + s) + la * (0.35f + 0.75f * run);
                if (c != null) {                                                 // coil before a strike, extend through it
                    float w = c.weight(t), now = c.speed(side + "Arm", rest, t, 0.8f), soon = c.speed(side + "Arm", rest, t + 2.5f, 3f);
                    float coil = Mth.clamp(soon * 0.62f, 0, 1.15f) * (1 - Mth.clamp(now * 1.4f, 0, 0.92f));
                    flex = Mth.lerp(w, flex, 0.16f + coil);
                }
                fore.xRot -= flex;
            }
            // legs: gait knee bend + inverse kinematics so lowered hips fold the knees instead of sinking the feet
            ModelPart leg = bones.get(side + "Leg"), shin = bones.get(side + "Shin"), foot = bones.get(side + "Foot");
            boolean air = !e.onGround() && Math.abs(e.getDeltaMovement().y) > 0.09 && !e.isNoAi();
            float drop = root.y + (bones.containsKey("body") ? bones.get("body").y - rest.get("body")[1] : 0);
            float swing = (right ? Mth.sin(ph) : -Mth.sin(ph)) * la, gait = Math.max(0, swing) * (0.9f + 0.5f * run) + la * 0.1f;
            if (air) { shin.xRot += 0.55f + 0.2f * s; leg.xRot -= 0.25f - 0.2f * s; foot.xRot += 0.55f; continue; }
            float th = leg.xRot, need = Mth.clamp((legLen - drop) / (legLen * Math.max(0.35f, Mth.cos(th) * Mth.cos(leg.zRot))), 0.45f, 1f);
            float phi = Math.max(2f * (float) Math.acos(need), gait * (c != null ? 1 - c.weight(t) : 1f));
            leg.xRot -= phi * 0.5f; shin.xRot += phi;
            foot.xRot += Mth.clamp(-(leg.xRot + shin.xRot) * 0.75f, -0.7f, 0.7f) - Math.max(0, -swing) * 0.25f;
        }
        // planted stance: hips sink with the stride so at least one foot stays on the ground
        ModelPart rl = bones.get("rightLeg"), ll = bones.get("leftLeg");
        if (root.y > -0.6f && !bones.containsKey("noSink")) {
            float hR = reach(rl, bones.get("rightShin")), hL = reach(ll, bones.get("leftShin"));
            float sink = legLen - Math.max(hR, hL);
            if (sink > 0) root.y += Math.min(sink, 4f) - Math.min(root.y > 0 ? root.y : 0, Math.min(sink, 4f));
        }
    }
    private float reach(ModelPart leg, ModelPart shin) {
        float a = rest.get("rightShin")[1], b = legLen - a;
        return (Mth.cos(leg.xRot) * a + Mth.cos(leg.xRot + shin.xRot) * b) * Mth.cos(leg.zRot);
    }

    private float hitFlash, dim = 1;
    /** Hits flash white for an instant and the dying lose their colour, instead of the vanilla red paint. */
    @Override public void renderToBuffer(PoseStack ps, VertexConsumer vc, int light, int overlay, float r, float g, float b, float a) {
        if (overlay >> 16 == OverlayTexture.v(true)) {
            overlay = OverlayTexture.pack(OverlayTexture.u(hitFlash), OverlayTexture.v(false));
            r *= dim; g *= dim; b *= dim;
        }
        root.render(ps, vc, light, overlay, r, g, b, a);
    }
}
