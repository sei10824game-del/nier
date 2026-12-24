package com.nier.automata.core;

import net.minecraft.core.particles.ParticleOptions;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.util.Mth;
import net.minecraft.world.level.Level;
import net.minecraft.world.phys.Vec3;

/**
 * Shared server-side visual effects: crescent slashes, layered beams, shockwave rings, impact bursts.
 * The big shapes are drawn by the client (client/Vfx) from one small packet each; sparks and smoke are {@link Glow} particles. No-ops on the client.
 */
public final class Fx {
    private Fx() {}

    /** Colour themes (rgb). */
    public static final int YORHA = 0xe8e0ff, YORHA_DEEP = 0x8a5cff, MACHINE = 0xff3a2a, MACHINE_HOT = 0xffb040, HACK = 0x40e8ff, BLOOD = 0xc01020;

    /** Effect ids understood by the client (client/Vfx). */
    public static final int V_SLASH = 0, V_BEAM = 1, V_SHOCK = 2, V_BURST = 3, V_PILLAR = 4, V_FLASH = 5;

    public static Glow dust(int rgb, float size) { return new Glow(Glow.MOTE, rgb, rgb, size, 13); }
    public static Glow fade(int from, int to, float size) { return new Glow(Glow.MOTE, from, to, size, 13); }
    public static Glow spark(int rgb, float size) { return new Glow(Glow.SPARK, 0xffffff, rgb, size, 11); }
    public static Glow smoke(int rgb, float size) { return new Glow(Glow.SMOKE, rgb, 0x101014, size, 34); }

    /** sendParticles, with blocky vanilla particles swapped for the mod's own soft ones. */
    public static void send(ServerLevel l, ParticleOptions o, double x, double y, double z, int n, double dx, double dy, double dz, double speed) {
        if (o == ParticleTypes.EXPLOSION || o == ParticleTypes.EXPLOSION_EMITTER) {
            double r = o == ParticleTypes.EXPLOSION ? 1.6 : 3.5; burst(l, new Vec3(x, y, z), MACHINE_HOT, (int) (8 * r)); smokeBall(l, new Vec3(x, y, z), r * 0.5, (int) (5 * r)); return;
        }
        if (o == ParticleTypes.FLASH) { Net.play(l, V_FLASH, 0xffffff, new Vec3(x, y, z), 2f); return; }
        l.sendParticles(style(o), x, y, z, n, dx, dy, dz, speed);
    }
    private static ParticleOptions style(ParticleOptions o) {
        if (o == ParticleTypes.END_ROD) return dust(0xfff4e0, 0.9f);
        if (o == ParticleTypes.CRIT || o == ParticleTypes.FIREWORK) return spark(0xffc060, 0.8f);
        if (o == ParticleTypes.ELECTRIC_SPARK) return spark(0x70d8ff, 0.7f);
        if (o == ParticleTypes.ENCHANTED_HIT || o == ParticleTypes.WITCH || o == ParticleTypes.PORTAL || o == ParticleTypes.REVERSE_PORTAL || o == ParticleTypes.DRAGON_BREATH) return fade(0xd080ff, 0x5010c0, 1.2f);
        if (o == ParticleTypes.SOUL_FIRE_FLAME || o == ParticleTypes.SOUL) return fade(0xb0ffff, 0x1080ff, 1.2f);
        if (o == ParticleTypes.FLAME || o == ParticleTypes.SMALL_FLAME || o == ParticleTypes.LAVA) return fade(0xffd880, 0xff3008, o == ParticleTypes.SMALL_FLAME ? 0.9f : 1.5f);
        if (o == ParticleTypes.SMOKE) return smoke(0x3a3a40, 0.8f);
        if (o == ParticleTypes.LARGE_SMOKE || o == ParticleTypes.CAMPFIRE_COSY_SMOKE) return smoke(0x34343a, 1.9f);
        if (o == ParticleTypes.CLOUD || o == ParticleTypes.POOF) return smoke(0xa8a498, 1.2f);
        if (o == ParticleTypes.HAPPY_VILLAGER || o == ParticleTypes.HEART) return fade(0xd8ffd0, 0x30c070, 1.0f);
        if (o == ParticleTypes.ENCHANT || o == ParticleTypes.NOTE) return spark(0xf0e8c8, 0.55f);
        if (o == ParticleTypes.SWEEP_ATTACK) return spark(0xfff4d8, 1.1f);
        if (o == ParticleTypes.SQUID_INK) return smoke(0x0c0812, 1.5f);
        return o;
    }
    /** Harmless-to-blocks blast: vanilla damage and knockback without its white puffs and sound. */
    public static void explode(net.minecraft.world.entity.Entity src, double x, double y, double z, float power) {
        if (!(src.level() instanceof ServerLevel l)) return;
        var ex = new net.minecraft.world.level.Explosion(l, src, x, y, z, power, false, net.minecraft.world.level.Explosion.BlockInteraction.KEEP);
        if (net.minecraftforge.event.ForgeEventFactory.onExplosionStart(l, ex)) return;
        ex.explode(); ex.getHitPlayers().keySet().forEach(p -> p.hurtMarked = true);      // sends the push to the client
        send(l, ParticleTypes.EXPLOSION, x, y, z, 1, 0, 0, 0, 0);
        l.playSound(null, x, y, z, Snd.EXPLODE, src.getSoundSource(), 0.8f + power * 0.3f, 1.25f - power * 0.12f);
    }
    /** Path of a shot during one tick: stretched tracers for bullets, a dense glowing tail with a bright head for everything else. */
    public static void trail(ServerLevel l, Vec3 a, Vec3 b, ParticleOptions o, double size) {
        ParticleOptions p = style(o); Vec3 d = b.subtract(a); int style = p instanceof Glow g ? g.style() : Glow.MOTE;
        int n = net.minecraft.util.Mth.clamp((int) Math.ceil(d.length() / (style == Glow.SPARK ? 0.9 : 0.32)), 1, 8);
        for (int k = 0; k < n; k++) {
            Vec3 q = a.lerp(b, (k + l.random.nextDouble()) / n);
            if (style == Glow.SPARK) l.sendParticles(p, q.x, q.y, q.z, 0, d.x, d.y, d.z, 0.35);
            else l.sendParticles(p, q.x, q.y, q.z, 1, size * 0.12, size * 0.12, size * 0.12, 0.004);
        }
        if (style == Glow.MOTE) l.sendParticles(new Glow(Glow.MOTE, 0xffffff, 0xffffff, (float) (size * 4), 3), b.x, b.y, b.z, 1, 0, 0, 0, 0);
        if (o == ParticleTypes.FLAME) l.sendParticles(smoke(0x55524e, 0.7f), a.x, a.y, a.z, 1, 0.05, 0.05, 0.05, 0.01);
    }
    private static void smokeBall(ServerLevel l, Vec3 c, double r, int n) { l.sendParticles(smoke(0x44403c, (float) (1.6 + r)), c.x, c.y, c.z, n, r, r * 0.6, r, 0.03); }
    private static void p(ServerLevel l, ParticleOptions o, Vec3 v, int n, double sp, double speed) { l.sendParticles(o, v.x, v.y, v.z, n, sp, sp, sp, speed); }

    /**
     * Crescent slash in front of an entity. center = shoulder height point, yaw = facing (deg), tiltDeg = roll of the slash plane
     * (0 horizontal sweep, 90 vertical chop), arcDeg = sweep angle, reach = radius, dir = +1/-1 sweep direction.
     */
    public static void slash(Level lv, Vec3 center, float yawDeg, double tiltDeg, double arcDeg, double reach, int rgb, int dir) {
        if (!(lv instanceof ServerLevel l)) return;
        Net.play(l, V_SLASH, rgb, center, yawDeg, (float) tiltDeg, (float) arcDeg, (float) reach, dir);
        double yaw = Math.toRadians(yawDeg); Vec3 fwd = new Vec3(-Math.sin(yaw), 0, Math.cos(yaw));
        p(l, spark(rgb, 0.8f), center.add(fwd.scale(reach * 0.8)), 5, reach * 0.22, 0.25);
    }

    /** Layered beam: white core, coloured sheath, twisting strands; flares at both ends. Call every tick while the beam is on. */
    public static void beam(Level lv, Vec3 from, Vec3 to, int rgb, double radius) {
        if (!(lv instanceof ServerLevel l)) return;
        Vec3 d = to.subtract(from); if (d.lengthSqr() < 0.01) return;
        Net.play(l, V_BEAM, rgb, from, (float) d.x, (float) d.y, (float) d.z, (float) radius);
        p(l, spark(rgb, 0.9f), to, 3, 0.1, 0.35);
    }

    /** Expanding ground shockwave ring (one frame: call per tick with growing radius, or once with a final radius). */
    public static void shock(Level lv, Vec3 c, double r, int rgb) {
        if (!(lv instanceof ServerLevel l)) return;
        Net.play(l, V_SHOCK, rgb, c, (float) r);
        int n = Mth.clamp((int) (r * 3), 4, 24);
        for (int i = 0; i < n; i++) { double a = (i + l.random.nextDouble()) * Math.PI * 2 / n; p(l, smoke(0x8a8478, 1.1f + (float) Math.min(1.2, r * 0.15)), c.add(Math.cos(a) * r, 0.15, Math.sin(a) * r), 1, 0.08, 0.02); }
    }

    /** Radial spark burst + flash. */
    public static void burst(Level lv, Vec3 c, int rgb, int n) {
        if (!(lv instanceof ServerLevel l)) return;
        Net.play(l, V_BURST, rgb, c, n);
        p(l, spark(rgb, 1f), c, n, 0.15, 0.45);
        p(l, fade(0xffffff, rgb, 1.1f), c, n / 3, 0.3, 0.05);
    }

    /** Vertical column of light with rising motes. */
    public static void pillar(Level lv, Vec3 base, double height, double r, int rgb) {
        if (!(lv instanceof ServerLevel l)) return;
        Net.play(l, V_PILLAR, rgb, base, (float) height, (float) r);
        l.sendParticles(fade(0xffffff, rgb, 1f), base.x, base.y + height * 0.4, base.z, 5, r * 0.5, height * 0.3, r * 0.5, 0.03);
    }
}
