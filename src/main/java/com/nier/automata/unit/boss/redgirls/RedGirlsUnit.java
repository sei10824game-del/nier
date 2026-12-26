package com.nier.automata.unit.boss.redgirls;

import com.nier.automata.core.Fx;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.network.chat.Component;
import net.minecraft.network.syncher.EntityDataAccessor;
import net.minecraft.network.syncher.EntityDataSerializers;
import net.minecraft.network.syncher.SynchedEntityData;
import net.minecraft.sounds.SoundEvent;
import net.minecraft.world.damagesource.DamageSource;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.EntityDimensions;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.Pose;
import net.minecraft.world.entity.ai.attributes.Attributes;
import net.minecraft.world.entity.player.Player;
import com.nier.automata.core.Snd;
import com.nier.automata.core.Skill;
import com.nier.automata.unit.boss.BossFx;
import com.nier.automata.unit.boss.BossOrb;
import com.nier.automata.unit.boss.BossUnit;
import java.util.ArrayList;
import java.util.List;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.level.Level;
import net.minecraft.world.phys.Vec3;

/**
 * The Red Girls - twin avatars of the machine network, fought as one unit. Alternating crimson volleys, glyph
 * lattice beams, hands erupting from the ground, twin blink strikes. At 50% HP: Network Manifest -> form 1 adding
 * sweeping network tendrils and converging homing orbs.
 */
public class RedGirlsUnit extends BossUnit {
    public static final int VOLLEY = 1, LATTICE = 2, HANDS = 3, BLINK = 4, MANIFEST = 5, TENDRILS = 6, CONVERGE = 7, REPLICATE = 8, FRACTURE = 9, DUEL = 10, SPHERES = 11;
    static final int CRIMSON = 0xff1830, BLACK = 0x200008;
    private final List<Vec3> marks = new ArrayList<>();
    private Vec3 center = Vec3.ZERO;

    public RedGirlsUnit(EntityType<? extends RedGirlsUnit> t, Level l) { super(t, l); setNoGravity(true); }

    // ---- "We are one, and yet we are many": the twins (main body) plus every girl they have divided into ----
    private static final int MAX = 24;
    private static final EntityDataAccessor<Integer> SIDE = SynchedEntityData.defineId(RedGirlsUnit.class, EntityDataSerializers.INT);   // 0 = main body, 1 / 2 = copy of terminal alpha / beta
    private static final EntityDataAccessor<Float> SIZE = SynchedEntityData.defineId(RedGirlsUnit.class, EntityDataSerializers.FLOAT);
    private final List<RedGirlsUnit> copies = new ArrayList<>();
    private RedGirlsUnit main;                  // copies only
    private float rate;                         // main body: consciousness data saturation, 1 = the ego fractures
    private int next = 20, idleTime, lines, wait = 40;
    private double slot, spin, radius, alt;     // copies: place in the swarm

    @Override protected void defineSynchedData() { super.defineSynchedData(); entityData.define(SIDE, 0); entityData.define(SIZE, 1f); }
    public boolean isCopy() { return entityData.get(SIDE) != 0; }
    @Override public float detail() { return isCopy() ? 0.45f : 1f; }
    public float size() { return entityData.get(SIZE); }
    @Override public EntityDimensions getDimensions(Pose p) { return isCopy() ? EntityDimensions.scalable(0.75f * size(), 2.1f * size()) : super.getDimensions(p); }
    @Override public void onSyncedDataUpdated(EntityDataAccessor<?> key) { super.onSyncedDataUpdated(key); if (SIDE.equals(key) || SIZE.equals(key)) refreshDimensions(); }
    @Override public void addAdditionalSaveData(CompoundTag t) { super.addAdditionalSaveData(t); t.putFloat("Saturation", rate); }
    @Override public void readAdditionalSaveData(CompoundTag t) { super.readAdditionalSaveData(t); rate = t.getFloat("Saturation"); }
    @Override public boolean shouldBeSaved() { return !isCopy() && super.shouldBeSaved(); }        // the main body divides again after a reload
    @Override protected boolean shouldDropLoot() { return !isCopy(); }
    @Override protected Component bossName() {
        return isCopy() ? null : Component.translatable("nierautomata.red_girls.bar", getType().getDescription(), (int) (rate * 100));
    }
    /** Cutting the main body down never ends it while its ego is whole: it only divides faster. */
    @Override protected int revives() { return isCopy() || getForm() == 2 ? 0 : 99; }
    @Override public void die(DamageSource src) {
        super.die(src);
        if (isCopy()) { if (main != null) main.next = Math.min(main.next, 15); }
        else if (isAlive() && !level().isClientSide) { rate = Math.min(1, rate + 0.25f); for (int i = 0; i < 5; i++) divide(position()); }
    }
    @Override public void remove(RemovalReason r) { super.remove(r); if (!level().isClientSide) for (RedGirlsUnit c : List.copyOf(copies)) c.scatter(); }
    /** After the fracture alpha and beta are each other's enemies. */
    private boolean rival(Entity e) { return e instanceof RedGirlsUnit o && main != null && o.main == main && main.getForm() == 2 && !o.entityData.get(SIDE).equals(entityData.get(SIDE)); }
    @Override public boolean isEnemy(LivingEntity e) { return rival(e) || super.isEnemy(e); }
    @Override public boolean isAlliedTo(Entity e) { return !rival(e) && super.isAlliedTo(e); }

    @Override protected Skill forcedSkill() {
        if (isCasting() || isCopy()) return null;
        if (getForm() == 2) return skillById(DUEL);
        if (rate >= 1) return skillById(FRACTURE);
        return super.forcedSkill();
    }

    /** One more girl steps out of a random member of the swarm. */
    private void divide(Vec3 from) {
        copies.removeIf(Entity::isRemoved);
        if (copies.size() >= MAX || !(getType().create(level()) instanceof RedGirlsUnit c)) return;
        float r = random.nextFloat(), s = r < 0.09f ? 3.5f + random.nextFloat() * 2 : r < 0.3f ? 1.5f + random.nextFloat() : 0.75f + random.nextFloat() * 0.4f;   // some of them are giants
        c.main = this; c.entityData.set(SIDE, 1 + copies.size() % 2); c.entityData.set(SIZE, s);
        c.goalSelector.removeAllGoals(g -> true); c.targetSelector.removeAllGoals(g -> true); c.noPhysics = true; c.xpReward = 2;
        c.getAttribute(Attributes.MAX_HEALTH).setBaseValue(18 * s); c.setHealth(c.getMaxHealth()); c.getAttribute(Attributes.ARMOR).setBaseValue(0);
        c.slot = random.nextDouble() * Math.PI * 2; c.spin = (random.nextBoolean() ? 1 : -1) * (0.002 + random.nextDouble() * 0.006);
        c.radius = s > 3 ? 13 + random.nextDouble() * 5 : 5 + random.nextDouble() * 10; c.alt = s > 3 ? -s : random.nextInt(3) == 0 ? 0.2 : 1 + random.nextDouble() * 7;   // giants rise out of the ground
        c.wait = 30 + random.nextInt(60); c.moveTo(from.x, from.y, from.z, getYRot(), 0); level().addFreshEntity(c); copies.add(c);
        Vec3 m = from.add(0, 1.2 * s, 0); Fx.burst(level(), m, 0xffffff, 8); Fx.shock(level(), from, 0.8 + s * 0.6, CRIMSON); c.playSound(Snd.CHIME, 1f, 0.7f + random.nextFloat() * 0.6f);
    }
    private void divide(int n) { for (int i = 0; i < n; i++) divide(copies.isEmpty() || random.nextInt(3) == 0 ? position() : copies.get(random.nextInt(copies.size())).position()); }
    private int copies() { return main.copies.size(); }
    private void scatter() { Fx.burst(level(), position().add(0, getBbHeight() * 0.5, 0), 0xffffff, 10); discard(); }
    /** Slow glassy sphere, the only weapon the girls had in the original fight. */
    private void sphere(Vec3 from, Vec3 dir, double speed, float size) {
        BossFx.orb(this, from, dir.normalize().scale(speed), isCopy() ? 0.3f : 0.5f, CRIMSON, size, BossOrb.STRAIGHT, 190).look(com.nier.automata.core.Shot.EGO);
    }
    private float orbSize() { return 0.4f + random.nextFloat() * random.nextFloat() * 1.3f; }

    @Override public double preferredRange() { return 7; }
    @Override public void aiStep() {
        super.aiStep();
        if (level().isClientSide) return;
        if (isCopy()) { swarm(); return; }
        // hovers about a block above its target's feet (or the ground when idle)
        LivingEntity t = getTarget();
        double want = t != null ? t.getY() + 1.0 : getY() - (onGround() ? 0 : 0.5);
        setDeltaMovement(getDeltaMovement().multiply(1, 0.8, 1).add(0, Math.max(-0.04, Math.min(0.04, (want - getY()) * 0.05)), 0));
        copies.removeIf(Entity::isRemoved);
        if (!isAlive() || getForm() == 2 || getSkillId() == FRACTURE) return;
        if (t == null) { if (++idleTime > 200) { for (RedGirlsUnit c : List.copyOf(copies)) c.scatter(); rate = Math.max(0, rate - 0.002f); lines = 0; } return; }
        idleTime = 0;
        if (--next <= 0) { divide(rate > 0.5f ? 2 : 1); next = (int) (65 - 45 * rate); }
        rate = Math.min(1, rate + 0.00015f + 0.00003f * copies.size());                              // the more of them are left alive, the sooner it breaks
        if (rate >= 0.25f * (lines + 1) && lines < 3) { lines++; say("red_girls.rate", lines * 25); }
    }
    /** Copies: drift around the target at their own height and distance, throwing spheres; turn on each other once the ego has fractured. */
    private void swarm() {
        if (main == null || !main.isAlive()) { scatter(); return; }
        boolean broken = main.getForm() == 2, gather = main.getSkillId() == FRACTURE; int side = entityData.get(SIDE);
        LivingEntity t = main.getTarget(); Vec3 want, c = t != null ? t.position() : main.position(); slot += spin;
        double pull = 0.006, max = 0.12;
        if (broken) {
            t = null; double best = 1e9;
            for (RedGirlsUnit o : main.copies) if (o.isAlive() && rival(o) && distanceToSqr(o) < best) { best = distanceToSqr(o); t = o; }
            if (t == null) { scatter(); return; }
            want = t.position(); pull = 0.02; max = 0.45;
            if (tickCount % 12 == getId() % 12 && best < Math.pow(1.2 + (getBbWidth() + t.getBbWidth()) * 0.7, 2)) {
                Fx.slash(level(), position().add(0, getBbHeight() * 0.6, 0), getYRot(), random.nextInt(90) - 45, 120, 1.2 + size(), side == 1 ? CRIMSON : 0xffffff, 1);
                playSound(Snd.SLASH, 0.6f, 1.2f + random.nextFloat() * 0.4f); t.hurt(damageSources().mobAttack(this), 5 * size()); setDeltaMovement(getDeltaMovement().scale(-0.8));
            }
        } else if (gather) {
            Vec3 r = BossFx.fwd(main).yRot((float) Math.PI / 2).scale(side == 1 ? 8 : -8);
            want = main.position().add(r).add(Math.cos(slot) * radius * 0.25, Math.max(0, alt * 0.3), Math.sin(slot) * radius * 0.25); pull = 0.03; max = 0.6;
        } else want = c.add(Math.cos(slot) * radius, alt + Math.sin(tickCount * 0.03 + slot) * 0.5, Math.sin(slot) * radius);
        setTarget(t);
        Vec3 v = getDeltaMovement().scale(0.9).add(want.subtract(position()).scale(pull)); setDeltaMovement(v.length() > max ? v.normalize().scale(max) : v);
        if (t != null) faceTarget(t, 8);
        Skill s = activeSkill();
        if (s != null) { s.tick.run(this, t, skillTime); if (skillTime + 1 >= s.duration) endSkill(); }
        else if (t != null && !broken && !gather && --wait <= 0) { startSkill(skillById(SPHERES)); wait = 60 + copies() * 3 + random.nextInt(80); }
    }
    // projections, not machines: no soot, no clanking
    @Override protected void ambient() { if (random.nextInt(isCopy() ? 6 : 3) == 0) mote(Fx.fade(0xffffff, CRIMSON, 0.4f), 0, 1, 0.02); }
    @Override public void handleEntityEvent(byte id) { if (id != 60) super.handleEntityEvent(id); else for (int i = 0; i < 24; i++) mote(Fx.fade(0xffffff, CRIMSON, 0.6f), 0, 1, 0.12); }
    @Override protected void tickDeath() { if (isCopy() && ++deathTime >= 6 && !level().isClientSide) { level().broadcastEntityEvent(this, (byte) 60); remove(RemovalReason.KILLED); } else if (!isCopy()) super.tickDeath(); }
    @Override protected SoundEvent getHurtSound(DamageSource s) { return Snd.CHIME; }
    @Override protected SoundEvent getDeathSound() { return Snd.CHIME; }
    @Override protected void onAlert() { if (!isCopy()) super.onAlert(); }

    /** Position of twin a (left) or b (right). */
    private Vec3 twin(boolean a) { return BossFx.at(this, 0.3, 1.4).add(BossFx.fwd(this).yRot((float) Math.PI / 2).scale(a ? 0.6 : -0.6)); }

    @Override protected List<Skill> createSkills() {
        return List.of(
            new Skill(VOLLEY, "Crimson Volley", 30, 40, 3, 26, (u, t, k) -> {
                RedGirlsUnit r = (RedGirlsUnit) u;
                if (k == 10 || k == 18) for (int i = -2; i <= 2; i++) {
                    Vec3 from = r.twin(k == 10), d = t == null ? BossFx.fwd(u) : t.getEyePosition().subtract(from).normalize();
                    r.sphere(from, d.yRot(i * 0.24f).add(0, r.random.nextDouble() * 0.1, 0), 0.2 + r.random.nextDouble() * 0.08, r.orbSize());
                }
                if (k == 10 || k == 18) BossFx.sound(u, Snd.CHIME, 2, 0.5f);
            }).weight(4),
            new Skill(LATTICE, "Glyph Lattice", 60, 120, 0, 20, (u, t, k) -> {
                if (k == 8 && t != null) center = t.position();
                if (k >= 8 && k < 20 && k % 3 == 2)
                    for (int i = -1; i <= 1; i++) {
                        for (double d = -6; d <= 6; d += 1.5) {
                            BossFx.puff(u, center.add(i * 3, 0.1, d), BossFx.dust(CRIMSON, 1f), 1, 0);
                            BossFx.puff(u, center.add(d, 0.1, i * 3), BossFx.dust(CRIMSON, 1f), 1, 0);
                        }
                    }
                if (k >= 20 && k <= 44) {
                    float m = k % 2 == 0 ? 0.35f : 0f;
                    boolean xs = (k / 8) % 2 == 0;   // lattice alternates direction every 8 ticks
                    for (int i = -1; i <= 1; i++) {
                        if (xs) BossFx.beam(u, center.add(i * 3, 0.8, -7), new Vec3(0, 0, 1), 14, 0.5, m, BossFx.dust(CRIMSON, 1.6f));
                        else BossFx.beam(u, center.add(-7, 0.8, i * 3), new Vec3(1, 0, 0), 14, 0.5, m, BossFx.dust(CRIMSON, 1.6f));
                    }
                    if (k % 8 == 4) BossFx.sound(u, Snd.CHIME, 2, 1.8f);
                }
            }).weight(2),
            new Skill(HANDS, "Grasping Hands", 40, 90, 0, 18, (u, t, k) -> {
                if (k == 8 && t != null) {
                    marks.clear(); marks.add(t.position());
                    Vec3 v = t.getDeltaMovement(); marks.add(t.position().add(v.x * 15, 0, v.z * 15));
                    marks.add(t.position().add(new Vec3(2.5, 0, 0).yRot(u.getRandom().nextFloat() * 6.28f)));
                }
                if (k >= 8 && k < 20 && k % 3 == 2) for (Vec3 m : marks) BossFx.warn(u, m, 1.4, CRIMSON);
                if (k == 20) { for (Vec3 m : marks) BossFx.pillar(u, m, 1.4, 1.4f, BossFx.dust(BLACK, 2.5f)); BossFx.sound(u, Snd.SPELL, 2, 0.5f); }
            }).weight(3),
            new Skill(BLINK, "Twin Blink", 30, 70, 0, 16, (u, t, k) -> {
                if (k == 6) BossFx.blink(u, t, 1.8, 90, CRIMSON);
                if (k == 12 || k == 22) { BossFx.arc(u, 2.8, 80, 1.2f, 1.0); BossFx.sound(u, Snd.SLASH, 1, 1.5f); }
                if (k == 18) BossFx.blink(u, t, 1.8, -90, CRIMSON);
            }).weight(3),
            phase(0.5f, 1, new Skill(MANIFEST, "Network Manifest", 60, 0, 0, 99, (u, t, k) -> {
                if (k % 3 == 0) BossFx.ring(u, u.position().add(0, 0.2, 0), 1 + k * 0.1, BossFx.dust(CRIMSON, 1.5f), 18);
                if (k % 5 == 0) BossFx.puff(u, u.position().add(0, 1.5, 0), ParticleTypes.REVERSE_PORTAL, 20, 1);
                if (k == 40) { u.setForm(1); BossFx.blast(u, u.position(), 7, 1.2f, 3.0, false); BossFx.sound(u, Snd.EXPLODE_BIG, 1, 1.8f); }
            })),
            new Skill(TENDRILS, "Network Tendrils", 50, 100, 0, 14, (u, t, k) -> {
                RedGirlsUnit r = (RedGirlsUnit) u;
                if (k >= 16 && k <= 40) {
                    double a = Math.toRadians(-70 + (k - 16) * 140.0 / 24);
                    float m = k % 2 == 0 ? 0.3f : 0f;
                    BossFx.beam(u, r.twin(true), BossFx.fwd(u).yRot((float) a), 13, 0.6, m, BossFx.dust(CRIMSON, 2f));
                    BossFx.beam(u, r.twin(false), BossFx.fwd(u).yRot((float) -a), 13, 0.6, m, BossFx.dust(BLACK, 2f));
                    if (k % 6 == 0) BossFx.sound(u, Snd.HUM, 2, 2f);
                }
            }).forms(1, 1).weight(3).noTurn(),
            new Skill(CONVERGE, "Convergence", 50, 110, 0, 24, (u, t, k) -> {
                if (k == 14 && t != null) {
                    for (int i = 0; i < 12; i++) {
                        Vec3 dir = new Vec3(Math.cos(i * Math.PI / 6), 0, Math.sin(i * Math.PI / 6));
                        BossFx.orb(u, t.position().add(0, 1, 0).add(dir.scale(7)), dir.scale(0.22), 0.6f, CRIMSON, 0.6f, BossOrb.HOMING, 120).look(com.nier.automata.core.Shot.EGO);
                    }
                    BossFx.sound(u, Snd.SPELL, 2, 0.6f);
                }
            }).forms(1, 1).weight(2),
            // the twins shiver apart into a handful of copies at once
            new Skill(REPLICATE, "We Are Many", 44, 260, 0, 40, (u, t, k) -> {
                RedGirlsUnit r = (RedGirlsUnit) u;
                if (k == 4) { r.say(r.copies.size() < 6 ? "red_girls.many" : "red_girls.infinite"); BossFx.sound(u, Snd.SPELL, 2, 1.4f); }
                if (k % 4 == 0) BossFx.puff(u, u.position().add(0, 1.4, 0), Fx.fade(0xffffff, CRIMSON, 0.8f), 5, 0.6);
                if (k >= 18 && k <= 34 && k % 4 == 2) r.divide(u.position());
            }).when(u -> u.getForm() < 2 && ((RedGirlsUnit) u).copies.size() < MAX - 4).weight(8).noTurn(),
            // saturation 100%: every girl takes a side, then alpha and beta tear each other apart
            new Skill(FRACTURE, "Ego Fracture", 70, 0, 0, 99, (u, t, k) -> {
                RedGirlsUnit r = (RedGirlsUnit) u; u.setDeltaMovement(u.getDeltaMovement().scale(0.5));
                if (k == 2) { r.say("red_girls.rate", 100); BossFx.sound(u, Snd.CHARGE, 2, 0.5f); }
                if (k % 5 == 0) BossFx.ring(u, u.position().add(0, 0.2, 0), 1 + k * 0.08, BossFx.dust(0xffffff, 1.4f), 16);
                if (k == 34) r.say("red_girls.fracture");
                if (k == 50) {
                    u.setForm(2); for (RedGirlsUnit c : r.copies) if (c.entityData.get(SIDE) == 2) c.setForm(1);     // beta turns to network black
                    Fx.shock(u.level(), u.position(), 9, 0xffffff); BossFx.sound(u, Snd.EXPLODE_BIG, 1.5f, 1.6f);
                }
            }).noTarget().noTurn(),
            // the twins themselves: they strike each other until nothing is left
            new Skill(DUEL, "Alpha vs Beta", 40, 0, 0, 99, (u, t, k) -> {
                RedGirlsUnit r = (RedGirlsUnit) u; u.setDeltaMovement(u.getDeltaMovement().scale(0.6));
                if (k != 12 && k != 28) return;
                Vec3 hit = r.twin(k == 28); Fx.burst(u.level(), hit, k == 12 ? CRIMSON : 0xffffff, 14); Fx.slash(u.level(), hit, u.getYRot() + 90, k == 12 ? 40 : -40, 150, 2, k == 12 ? CRIMSON : 0xffffff, 1);
                BossFx.sound(u, Snd.SLASH_HEAVY, 1, 1.3f);
                Player p = u.level().getNearestPlayer(u, 48); if (p != null) u.setLastHurtByPlayer(p);              // whoever outlasted them earns the kill
                u.invulnerableTime = 0; u.hurt(u.damageSources().magic(), u.getMaxHealth() * 0.04f);
            }).noTarget().noTurn(),
            new Skill(SPHERES, "Energy Spheres", 30, 0, 0, 99, (u, t, k) -> {
                RedGirlsUnit r = (RedGirlsUnit) u; if (k != 13 || t == null) return;
                boolean giant = r.size() > 3; Vec3 from = u.position().add(BossFx.fwd(u).scale(0.6 * r.size())).add(0, 1.45 * r.size(), 0), d = t.getEyePosition().subtract(from).normalize();
                int n = giant ? 4 : 1 + r.random.nextInt(3);
                for (int i = 0; i < n; i++) r.sphere(from, d.add(r.random.nextGaussian() * 0.16, r.random.nextGaussian() * 0.06, r.random.nextGaussian() * 0.16), 0.13 + r.random.nextDouble() * 0.1, giant ? 0.9f + r.random.nextFloat() * 0.8f : r.orbSize());
                u.playSound(Snd.CHIME, 0.7f, giant ? 0.4f : 0.8f);
            })
        );
    }
}
