package com.nier.automata.client;

import com.google.gson.JsonObject;
import com.google.gson.JsonParser;
import com.nier.automata.NierAutomata;
import com.nier.automata.core.NierUnit;
import com.nier.automata.unit.machine.MachineUnit;
import java.io.IOException;
import java.util.HashMap;
import java.util.Map;
import net.minecraft.client.Minecraft;
import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.util.Mth;
import net.minecraft.world.entity.EntityType;

/**
 * Per-character body language from assets/nierautomata/stances.json: "calm" (standing), "fidget" (a gesture now and then), "fight" (guard while
 * hostile) and "run". Each bone holds offsets {xRot, yRot, zRot, x, y, z, wobble}. Preview offline with tools/dev/pose.py.
 */
final class Stances {
    private Stances() {}
    private static final Map<String, Map<String, Map<String, float[]>>> ALL = new HashMap<>();
    private static final Map<String, float[]> NONE = Map.of();

    static Map<String, Map<String, float[]>> of(NierUnit e) {
        if (ALL.isEmpty()) {
            try (var in = Minecraft.getInstance().getResourceManager().openAsReader(new ResourceLocation(NierAutomata.MODID, "stances.json"))) {
                for (var u : JsonParser.parseReader(in).getAsJsonObject().entrySet()) {
                    Map<String, Map<String, float[]>> kinds = new HashMap<>(); ALL.put(u.getKey(), kinds);
                    for (var k : u.getValue().getAsJsonObject().entrySet()) {
                        Map<String, float[]> bones = new HashMap<>(); kinds.put(k.getKey(), bones);
                        for (var b : ((JsonObject) k.getValue()).entrySet()) { float[] v = new float[7]; var a = b.getValue().getAsJsonArray(); for (int i = 0; i < a.size(); i++) v[i] = a.get(i).getAsFloat(); bones.put(b.getKey(), v); }
                    }
                }
            } catch (IOException ex) { throw new java.io.UncheckedIOException(ex); }
        }
        String id = EntityType.getKey(e.getType()).getPath();
        return ALL.getOrDefault(id, e instanceof MachineUnit m ? ALL.getOrDefault("machine_" + m.v.arch().name().toLowerCase() + (m.v.electric() ? "_electric" : ""), Map.of()) : Map.of());
    }

    static void apply(NierUnit e, Map<String, Map<String, float[]>> st, Map<String, ModelPart> bones, float la, float age) {
        float dt = Mth.clamp(age - e.poseAge, 0, 5); e.poseAge = age;
        e.guard += ((e.isAggressive() || e.isCasting() ? 1f : 0f) - e.guard) * Math.min(1, dt * 0.12f);
        float still = 1 - Mth.clamp(la * 2.6f, 0, 1), run = Mth.clamp((la - 0.5f) * 2.4f, 0, 1), g = e.guard;
        float cyc = (age + e.getId() * 97) % 420, f = Mth.clamp(Math.min(cyc / 9f, (70 - cyc) / 12f), 0, 1); f = f * f * (3 - 2 * f) * still * (1 - g);
        var calm = st.getOrDefault("calm", NONE); var fight = st.getOrDefault("fight", NONE);
        add(calm, bones, still * (1 - g) * (1 - f), still * (1 - g), age);                      // legs and hips keep their stand during a gesture
        add(st.getOrDefault("fidget", NONE), bones, f, f, age);
        add(fight, bones, g * (still + (1 - still) * 0.45f * (1 - run)), g * still, age);
        var sprint = st.getOrDefault("run", NONE);
        if (run > 0) for (String a : new String[]{"rightArm", "leftArm"}) if (sprint.containsKey(a)) { ModelPart p = bones.get(a); if (p != null) p.xRot *= 1 - 0.75f * run; }
        add(sprint, bones, run, run, age);
    }
    private static void add(Map<String, float[]> pose, Map<String, ModelPart> bones, float upper, float lower, float age) {
        if (upper <= 0 && lower <= 0) return;
        pose.forEach((n, v) -> {
            ModelPart p = bones.get(n); if (p == null) return;
            float w = n.equals("body") || n.endsWith("Leg") ? lower : upper;
            p.xRot += v[0] * w; p.yRot += v[1] * w; p.zRot += (v[2] + v[6] * Mth.sin(age * 0.55f)) * w; p.x += v[3] * w; p.y += v[4] * w; p.z += v[5] * w;
        });
    }
}
