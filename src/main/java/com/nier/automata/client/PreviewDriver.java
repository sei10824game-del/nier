package com.nier.automata.client;

import com.mojang.blaze3d.platform.Window;
import com.nier.automata.Modules;
import com.nier.automata.core.NierUnit;
import com.nier.automata.core.Skill;
import com.nier.automata.core.UnitModule;
import java.io.File;
import java.util.ArrayDeque;
import java.util.Arrays;
import java.util.Deque;
import java.util.HashSet;
import java.util.Set;
import net.minecraft.client.Minecraft;
import net.minecraft.client.Screenshot;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.world.entity.EntityType;
import net.minecraftforge.event.TickEvent;

/**
 * DEV ONLY (-Dnier.preview=1): walks every unit in a flat world and saves screenshots (idle + frames of each skill) to run/screenshots.
 * Optional: -Dnier.preview.ids=a,b  -Dnier.preview.skills=N
 */
public final class PreviewDriver {
    private record Step(int delay, Runnable run) {}
    private static final Deque<Step> queue = new ArrayDeque<>();
    private static int wait = 0, start = 0, idx = -1;
    private static NierUnit cur;
    private static boolean built;
    private static volatile boolean pending;
    private static void srv(Minecraft mc, Runnable r) { pending = true; mc.getSingleplayerServer().execute(() -> { try { r.run(); } finally { pending = false; } }); }

    private PreviewDriver() {}

    public static void onTick(TickEvent.ClientTickEvent e) {
        if (e.phase != TickEvent.Phase.END) return;
        Minecraft mc = Minecraft.getInstance();
        if (mc.player == null || mc.getSingleplayerServer() == null) return;
        if (mc.player.isDeadOrDying()) { mc.player.respawn(); return; }
        if (++start < 120) return;
        mc.options.hideGui = FIGHTS.isEmpty(); mc.getTutorial().setStep(net.minecraft.client.tutorial.TutorialSteps.NONE);
        if (!built) { built = true; build(mc); }
        if (pending) return;
        if (wait > 0) { wait--; return; }
        Step s = queue.poll();
        if (s == null) { if (queue.isEmpty()) { System.out.println("PREVIEW DONE"); mc.stop(); } return; }
        s.run.run(); wait = s.delay;
    }

    private static void build(Minecraft mc) {
        Set<String> only = new HashSet<>();
        String ids = System.getProperty("nier.preview.ids", "");
        if (!ids.isEmpty()) only.addAll(Arrays.asList(ids.split(",")));
        int maxSkills = Integer.getInteger("nier.preview.skills", 3);
        mc.options.fov().set(45); mc.options.bobView().set(false); mc.options.renderDistance().set(4); mc.options.cloudStatus().set(net.minecraft.client.CloudStatus.OFF);
        queue.add(new Step(5, () -> srv(mc, () -> { ServerLevel lv = mc.getSingleplayerServer().overworld(); lv.setDayTime(Integer.getInteger("nier.preview.time", 4000)); lv.getGameRules().getRule(net.minecraft.world.level.GameRules.RULE_DOMOBSPAWNING).set(false, mc.getSingleplayerServer()); lv.setWeatherParameters(999999, 0, false, false); stage(lv); lv.getGameRules().getRule(net.minecraft.world.level.GameRules.RULE_DAYLIGHT).set(false, mc.getSingleplayerServer()); })));
        queue.add(new Step(5, () -> { for (UnitModule<?> m : Modules.ALL) {                          // every skill needs its animation
            @SuppressWarnings("unchecked") NierUnit u = ((EntityType<? extends NierUnit>) m.type.get()).create(mc.level);
            if (mc.getEntityRenderDispatcher().getRenderer(u) instanceof net.minecraft.client.renderer.entity.LivingEntityRenderer<?, ?> r && r.getModel() instanceof NierModel<?> nm)
                for (Skill s : u.skills()) if (!nm.hasClip(s.id)) System.out.println("NOCLIP " + m.id() + " " + s.id + " " + s.name);
        } }));
        if (!FIGHTS.isEmpty()) { int k = 0; for (String p : FIGHTS.split(",")) fight(mc, p, k++); return; }
        int n = 0;
        for (UnitModule<?> m : Modules.ALL) {
            if (!only.isEmpty() && !only.contains(m.id())) continue;
            final int num = n++;
            queue.add(new Step(25, () -> spawn(mc, m, num)));
            queue.add(new Step(3, () -> shot(mc, String.format("%03d_%s_idle", num, m.id()))));
            for (int v = 1; v < VIEWS.length; v++) {
                final int vv = v;
                queue.add(new Step(6, () -> srv(mc, () -> camera(mc.getSingleplayerServer().getPlayerList().getPlayers().get(0), cur, Float.parseFloat(VIEWS[vv])))));
                queue.add(new Step(3, () -> shot(mc, String.format("%03d_%s_idle_v%d", num, m.id(), vv))));
            }
            if (maxSkills > 0) queue.add(new Step(0, () -> planSkills(mc, m, num, maxSkills)));
        }
    }

    /** Skills are only known once the entity exists, so they are queued lazily (inserted at the queue head in order). */
    private static void planSkills(Minecraft mc, UnitModule<?> m, int num, int max) {
        if (cur == null) return;
        Deque<Step> add = new ArrayDeque<>();
        int j = 0;
        for (Skill sk : cur.skills()) {
            if (j++ >= max) break;
            if (!ONLY_SKILLS.isEmpty() && !ONLY_SKILLS.contains(String.valueOf(sk.id))) continue;
            final int jj = sk.id, d = sk.duration;
            add.add(new Step(1, () -> srv(mc, () -> { if (cur != null) { var p = mc.getSingleplayerServer().getPlayerList().getPlayers().get(0); cur.setDeltaMovement(0, 0, 0); if (cur.position().distanceTo(new net.minecraft.world.phys.Vec3(0.5, cur.getY(), 0.5)) > 1) cur.teleportTo(0.5, STAGE + 1, 0.5); cur.setTarget(p); cur.startSkill(sk); } })));
            for (int t = 0; t < d; t++) {
                final int tt = t;
                add.add(new Step(0, () -> { if (cur != null && mc.level.getEntity(cur.getId()) instanceof NierUnit cu) cu.skillTime = tt; }));
                add.add(new Step(0, () -> srv(mc, () -> { if (cur != null) { cur.skillTime = tt; try { sk.tick.run(cur, cur.getTarget(), tt); } catch (Throwable ex) { System.out.println("SKILL ERR " + sk.name + " " + ex); } } })));
                for (int f = 0; f < FRAMES.length; f++) if (t == (int) (d * Float.parseFloat(FRAMES[f]))) { final int ff = f;
                    add.add(new Step(0, () -> shot(mc, String.format("%03d_%s_s%02d_%d", num, m.id(), jj, ff)))); }
            }
            add.add(new Step(3, () -> srv(mc, () -> { if (cur != null) cur.endSkill(); })));
        }
        // push in front, preserving order
        Step[] arr = add.toArray(new Step[0]);
        for (int i = arr.length - 1; i >= 0; i--) queue.addFirst(arr[i]);
    }

    private static final String[] FRAMES = System.getProperty("nier.preview.frames", "0.3,0.55").split(",");
    private static final Set<String> ONLY_SKILLS = new HashSet<>(Arrays.asList(System.getProperty("nier.preview.skill", "").isEmpty() ? new String[0] : System.getProperty("nier.preview.skill", "").split(",")));
    private static final int STAGE = 180;
    private static net.minecraft.world.phys.Vec3 upos = new net.minecraft.world.phys.Vec3(0.5, STAGE + 1, 0.5);

    /** Neutral photo studio: a pale floating floor high above the world. */
    private static void stage(ServerLevel lv) {
        var floor = net.minecraft.world.level.block.Blocks.SMOOTH_STONE.defaultBlockState();
        var alt = net.minecraft.world.level.block.Blocks.POLISHED_ANDESITE.defaultBlockState();
        for (int x = -40; x <= 40; x++) for (int z = -40; z <= 40; z++)
            lv.setBlock(new net.minecraft.core.BlockPos(x, STAGE, z), (Math.floorDiv(x, 4) + Math.floorDiv(z, 4)) % 2 == 0 ? floor : alt, 2);
    }

    /** Orbit the camera (= the player) around the unit: yaw 0 = straight in front of it. */
    private static void camera(net.minecraft.server.level.ServerPlayer p, NierUnit u, float orbit) {
        ServerLevel lv = p.serverLevel();
        double size = Math.max(u.getBbHeight() * 1.15, u.getBbWidth() * 1.5) + 0.35;
        double d = Math.max(1.8, size * 1.45 * Double.parseDouble(System.getProperty("nier.preview.dist", "1")));
        double a = Math.toRadians(orbit), el = Math.toRadians(Double.parseDouble(System.getProperty("nier.preview.pitch", "12")));
        double mid = u.getBbHeight() * 0.5;
        net.minecraft.world.phys.Vec3 c = upos.add(0, mid, 0);
        net.minecraft.world.phys.Vec3 eye = c.add(Math.sin(a) * Math.cos(el) * d, Math.sin(el) * d, -Math.cos(a) * Math.cos(el) * d);
        double dx = c.x - eye.x, dy = c.y - eye.y, dz = c.z - eye.z;
        float yaw = (float) Math.toDegrees(Math.atan2(dz, dx)) - 90f, pitch = (float) -Math.toDegrees(Math.atan2(dy, Math.sqrt(dx * dx + dz * dz)));
        p.getAbilities().mayfly = true; p.getAbilities().flying = true; p.onUpdateAbilities();
        p.setNoGravity(true); p.setInvulnerable(true); p.setDeltaMovement(0, 0, 0);
        p.teleportTo(lv, eye.x, eye.y - p.getEyeHeight(), eye.z, java.util.Set.of(), yaw, pitch);
    }

    private static void spawn(Minecraft mc, UnitModule<?> m, int num) {
        srv(mc, () -> {
            ServerLevel lv = mc.getSingleplayerServer().overworld();
            if (cur != null) cur.discard();
            java.util.List<net.minecraft.world.entity.Entity> all = new java.util.ArrayList<>(); lv.getAllEntities().forEach(all::add);
            for (var en : all) if (en != null && !(en instanceof net.minecraft.world.entity.player.Player)) en.discard();
            var p = mc.getSingleplayerServer().getPlayerList().getPlayers().get(0);
            p.setGameMode(net.minecraft.world.level.GameType.CREATIVE);
            @SuppressWarnings("unchecked") EntityType<? extends NierUnit> t = (EntityType<? extends NierUnit>) m.type.get();
            NierUnit u = t.create(lv);
            u.setNoAi(true); u.setInvulnerable(true); u.setPersistenceRequired();
            u.moveTo(upos.x, upos.y, upos.z, 180f, 0f); u.setYHeadRot(180f); u.setYBodyRot(180f);
            lv.addFreshEntity(u); cur = u;
            camera(p, u, Float.parseFloat(VIEWS[0]));
        });
    }
    private static final String[] VIEWS = System.getProperty("nier.preview.views", "35").split(",");

    /** -Dnier.preview.fight=a:b,c:d : real AI duels (hp=0.2 starts them wounded, to test forms and self-destructs) with the HUD on, a picture every "every" ticks ("shots" of them), camera from the side. */
    private static final String FIGHTS = System.getProperty("nier.preview.fight", "");
    private static final NierUnit[] PAIR = new NierUnit[2];
    private static void fight(Minecraft mc, String pair, int num) {
        String[] id = pair.split(":");
        queue.add(new Step(10, () -> srv(mc, () -> {
            ServerLevel lv = mc.getSingleplayerServer().overworld(); var p = mc.getSingleplayerServer().getPlayerList().getPlayers().get(0); p.setGameMode(net.minecraft.world.level.GameType.SPECTATOR);
            java.util.List<net.minecraft.world.entity.Entity> all = new java.util.ArrayList<>(); lv.getAllEntities().forEach(all::add);
            for (var en : all) if (en != null && !(en instanceof net.minecraft.world.entity.player.Player)) en.discard();
            for (int k = 0; k < 2; k++) for (UnitModule<?> m : Modules.ALL) if (m.id().equals(id[k])) {
                @SuppressWarnings("unchecked") NierUnit u = ((EntityType<? extends NierUnit>) m.type.get()).create(lv);
                u.setPersistenceRequired(); u.moveTo(k == 0 ? -4 : 5, STAGE + 1, 0.5, k == 0 ? -90 : 90, 0); u.setHealth(u.getMaxHealth() * Float.parseFloat(System.getProperty("nier.preview.hp", "1"))); if (k == 1 && Integer.getInteger("nier.preview.immortal", 0) == 1) u.setInvulnerable(true); lv.addFreshEntity(u); PAIR[k] = u;
            }
            PAIR[0].setTarget(PAIR[1]); PAIR[1].setTarget(PAIR[0]);
        })));
        int shots = Integer.getInteger("nier.preview.shots", 12), every = Integer.getInteger("nier.preview.every", 14);
        for (int k = 0; k < shots; k++) {
            final int kk = k;
            queue.add(new Step(every, () -> srv(mc, () -> {
                var p = mc.getSingleplayerServer().getPlayerList().getPlayers().get(0); var c = PAIR[0].position().add(PAIR[1].position()).scale(0.5);
                double h = Math.max(PAIR[0].getBbHeight(), PAIR[1].getBbHeight()), d = (6 + PAIR[0].distanceTo(PAIR[1]) * 0.75 + h * 1.1) * Double.parseDouble(System.getProperty("nier.preview.dist", "1"));
                p.getAbilities().mayfly = true; p.getAbilities().flying = true; p.onUpdateAbilities(); p.setNoGravity(true); p.setInvulnerable(true); p.setDeltaMovement(0, 0, 0);
                p.teleportTo(p.serverLevel(), c.x, STAGE + 1 + h * 0.75 + 0.6 - p.getEyeHeight() + 0.4, c.z + d, java.util.Set.of(), 180f, 12f);
            })));
            queue.add(new Step(1, () -> { cur = PAIR[0]; for (NierUnit u : PAIR) System.out.println("DUEL " + kk + " " + u.getName().getString() + " hp=" + (int) u.getHealth() + "/" + (int) u.getMaxHealth() + " form=" + u.getForm() + " skill=" + u.getSkillId() + "@" + u.skillTime + (u.isRemoved() ? " gone" : "")); shot(mc, String.format("f%02d_%s_%02d", num, pair.replace(':', '_'), kk)); }));
        }
    }

    private static void shot(Minecraft mc, String name) {
        System.out.println("SHOT " + name + " cur=" + (cur == null ? null : cur.isRemoved() + " hp=" + cur.getHealth() + " pos=" + cur.position()) + " client=" + (cur == null ? null : mc.level.getEntity(cur.getId())) + " player=" + mc.player.position() + " yaw=" + mc.player.getYRot());
        File dir = new File(mc.gameDirectory, "preview"); dir.mkdirs();
        Screenshot.grab(mc.gameDirectory, "../preview/" + name + ".png", mc.getMainRenderTarget(), c -> {});
    }
}
