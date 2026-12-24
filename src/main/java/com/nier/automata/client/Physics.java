package com.nier.automata.client;

import com.nier.automata.core.NierUnit;
import java.util.ArrayList;
import java.util.List;
import java.util.Map;
import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.util.Mth;

/** Damped springs for hanging parts. Each bone swings outward (away from the body at its azimuth) and sideways; skirts are also pushed by the legs. */
final class Physics {
    private record Bone(ModelPart part, String[] chain, float k, float d, float inertia, float limit, float leg, float dx, float dz, int seed) {}
    private final List<Bone> list = new ArrayList<>();
    private final Map<String, ModelPart> bones;

    /** Per-entity memory (stored on the unit, client only). */
    private static final class State { float[] s; float age = Float.NaN, yaw, vF, vS, vY, spin, pitch0, lastTorsoY; }

    Physics(Meshes.Rig rig, Map<String, ModelPart> bones) {
        this.bones = bones;
        rig.extra().forEach((n, x) -> {
            if (x.length != 6) return;
            List<String> ch = new ArrayList<>();
            for (String p = rig.parents().get(n); p != null; p = rig.parents().get(p)) ch.add(p);
            float az = x[5] * Mth.DEG_TO_RAD;
            list.add(new Bone(rig.bones().get(n), ch.toArray(new String[0]), x[0], x[1], x[2], x[3], x[4], Mth.sin(az), -Mth.cos(az), n.hashCode() & 1023));
        });
    }

    void apply(NierUnit e, float age) {
        if (list.isEmpty()) return;
        State st = e.clientAnim instanceof State q && q.s.length == list.size() * 4 ? q : null;
        if (st == null) { st = new State(); st.s = new float[list.size() * 4]; e.clientAnim = st; }
        float dt = age - st.age;
        float torsoY = 0; for (String n : new String[]{"root", "body", "torso", "chest"}) { ModelPart p = bones.get(n); if (p != null) torsoY += p.yRot; }
        boolean reset = !(dt >= 0 && dt < 12);
        if (reset) { st.yaw = e.yBodyRot; st.lastTorsoY = torsoY; dt = 0; st.vF = st.vS = st.vY = st.spin = 0; }
        st.age = age;
        if (dt > 0) {
            float yr = e.yBodyRot * Mth.DEG_TO_RAD; double mx = e.getX() - e.xo, my = e.getY() - e.yo, mz = e.getZ() - e.zo;
            float f = (float) (-Mth.sin(yr) * mx + Mth.cos(yr) * mz), s = (float) (Mth.cos(yr) * mx + Mth.sin(yr) * mz);   // forward, toward the unit's left
            float w = 1 - (float) Math.pow(0.55, dt);
            float dy = torsoY - st.lastTorsoY; if (Math.abs(dy) > 3) dy = 0;                                                // clips snap 2*pi back to 0
            float sp = (Mth.wrapDegrees(e.yBodyRot - st.yaw) * Mth.DEG_TO_RAD + dy) / dt;
            st.vF += (Mth.clamp(f, -1.2f, 1.2f) - st.vF) * w; st.vS += (Mth.clamp(s, -1f, 1f) - st.vS) * w; st.vY += (Mth.clamp((float) my, -1f, 1f) - st.vY) * w; st.spin += (Mth.clamp(sp, -1.2f, 1.2f) - st.spin) * w;
            st.yaw = e.yBodyRot; st.lastTorsoY = torsoY;
        }
        ModelPart rl = bones.get("rightLeg"), ll = bones.get("leftLeg"), rs = bones.get("rightShin"), ls = bones.get("leftShin");
        for (int i = 0; i < list.size(); i++) {
            Bone b = list.get(i); int o = i * 4; float[] s = st.s;
            float px = 0, pz = 0; for (String n : b.chain) { ModelPart p = bones.get(n); if (p != null) { px += p.xRot; pz += p.zRot; } }
            px += (root(bones).xRot);
            float wind = Mth.sin(age * 0.07f + b.seed) * 0.03f + Mth.sin(age * 0.19f + b.seed * 1.7f) * 0.015f;
            // desired displacement of the tip in body space: x = toward the unit's left, z = backward
            float tx = (-st.vS * 1.5f - st.spin * b.dz * 0.9f) * b.inertia + pz * 0.75f, tz = (st.vF * 1.9f + st.spin * b.dx * 0.9f) * b.inertia - px * 0.75f;
            float out = tx * b.dx + tz * b.dz, side = -tx * b.dz + tz * b.dx;
            out += Math.max(0, -st.vY) * 1.5f * b.inertia - Math.max(0, st.vY) * 0.4f + st.spin * st.spin * 0.7f * b.inertia + wind;
            out = Mth.clamp(out, -0.10f, b.limit); side = Mth.clamp(side + wind, -b.limit * 0.6f, b.limit * 0.6f);
            for (float r = dt; r > 1e-4f; r -= 0.5f) {
                float h = Math.min(0.5f, r), dd = (float) Math.pow(b.d, h);
                s[o + 2] = s[o + 2] * dd + (out - s[o]) * b.k * h; s[o + 3] = s[o + 3] * dd + (side - s[o + 1]) * b.k * h;
                s[o] += s[o + 2] * h; s[o + 1] += s[o + 3] * h;
            }
            if (reset) { s[o] = out; s[o + 1] = side; s[o + 2] = s[o + 3] = 0; }
            s[o] = Mth.clamp(s[o], -0.16f, b.limit * 1.25f); s[o + 1] = Mth.clamp(s[o + 1], -b.limit, b.limit);
            float oo = s[o];
            if (b.leg > 0 && rl != null) oo = Math.max(oo, Math.max(push(rl, rs, b, true), push(ll, ls, b, false)) * b.leg);
            float dx = oo * b.dx - s[o + 1] * b.dz, dz = oo * b.dz + s[o + 1] * b.dx;
            b.part.xRot += dz; b.part.zRot -= dx;
        }
    }
    private static ModelPart root(Map<String, ModelPart> m) { return m.get("root"); }
    /** How far a thigh swings into the panel's direction; panels on the other side react less. */
    private static float push(ModelPart leg, ModelPart shin, Bone b, boolean right) {
        float near = Mth.clamp(0.62f + (right ? -b.dx : b.dx) * 0.7f, 0.15f, 1f);
        return (-leg.zRot * b.dx + Mth.sin(leg.xRot) * b.dz) * near * 0.95f;
    }
}
