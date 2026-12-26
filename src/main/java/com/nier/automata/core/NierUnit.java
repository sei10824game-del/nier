package com.nier.automata.core;

import java.util.ArrayList;
import java.util.List;
import javax.annotation.Nullable;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.network.chat.Component;
import net.minecraft.network.syncher.EntityDataAccessor;
import net.minecraft.network.syncher.EntityDataSerializers;
import net.minecraft.network.syncher.SynchedEntityData;
import net.minecraft.server.level.ServerBossEvent;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.BossEvent;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.Mob;
import net.minecraft.world.entity.PathfinderMob;
import net.minecraft.world.entity.ai.goal.*;
import net.minecraft.world.entity.ai.goal.target.HurtByTargetGoal;
import net.minecraft.world.entity.ai.goal.target.NearestAttackableTargetGoal;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.level.Level;

/**
 * Base of every NieR unit. Hostility rules: Machines attack players, Androids and every non-NieR mob;
 * Androids attack Machines and every non-NieR mob (not players unless hit); every non-NieR mob attacks
 * NieR units (see NierEvents). Attacks are {@link Skill}s driven by {@link NierCombatGoal}.
 */
public abstract class NierUnit extends PathfinderMob {
    private static final EntityDataAccessor<Integer> SKILL_ID = SynchedEntityData.defineId(NierUnit.class, EntityDataSerializers.INT);
    private static final EntityDataAccessor<Integer> FORM = SynchedEntityData.defineId(NierUnit.class, EntityDataSerializers.INT);

    /** Ticks since the current skill started (kept in sync client+server). */
    public int skillTime;
    /** Client-side animation memory (hair/cloth springs, weapon trails); never touched by the server. */
    public Object clientAnim, clientTrail;
    private List<Skill> skills;
    private final java.util.Map<Integer, Integer> cooldowns = new java.util.HashMap<>();
    private ServerBossEvent bossBar;
    /** Client render state of the body language: combat guard 0..1 and the time it was last advanced. */
    public float guard, poseAge;

    protected NierUnit(EntityType<? extends NierUnit> type, Level level) { super(type, level); }

    public abstract Faction faction();
    /** All skills of this unit. Called once. */
    protected abstract List<Skill> createSkills();
    /** Distance the unit tries to keep to its target while no skill fits (2 = melee, larger = ranged). */
    public double preferredRange() { return 2.0; }
    /** Return a skill to force-start now (e.g. phase transition). Checked every tick, ignores cooldown/range. */
    @Nullable protected Skill forcedSkill() { return null; }
    /** Scales the distance up to which the full mesh is drawn (less for units that come in crowds). */
    public float detail() { return 1f; }
    /** Cooldown multiplier (enraged units attack more often). */
    protected float haste() { return 1f; }
    /** Hit from afar: arrows, pod fire, spells. */
    protected final boolean ranged(net.minecraft.world.damagesource.DamageSource src) {
        Entity a = src.getEntity();
        return a != null && a != this && (src.getDirectEntity() != a || distanceTo(a) > 5 + getBbWidth() / 2) && !src.is(net.minecraft.tags.DamageTypeTags.BYPASSES_INVULNERABILITY);
    }
    /** A line of dialogue for every player close by (lang key without the mod prefix). */
    public final void say(String key, Object... args) {
        for (Player p : level().players()) if (distanceToSqr(p) < 48 * 48) p.displayClientMessage(Component.translatable("nierautomata." + key, args), true);
    }
    /** Calls up to n units of the given id around this one, never more than cap of them nearby. Returns the newcomers. */
    public final List<NierUnit> summon(String id, int n, int cap, double r, double up) {
        List<NierUnit> out = new ArrayList<>();
        var type = net.minecraftforge.registries.ForgeRegistries.ENTITY_TYPES.getValue(new net.minecraft.resources.ResourceLocation(com.nier.automata.NierAutomata.MODID, id));
        if (type == null || !(level() instanceof net.minecraft.server.level.ServerLevel sl)) return out;
        n = Math.min(n, cap - sl.getEntities(type, getBoundingBox().inflate(32), e -> e.isAlive() && e != this).size());
        for (int i = 0; i < n; i++) if (type.create(sl) instanceof NierUnit u) {
            double a = random.nextDouble() * Math.PI * 2; u.moveTo(getX() + Math.cos(a) * r, getY() + up, getZ() + Math.sin(a) * r, getYRot(), 0);
            u.finalizeSpawn(sl, sl.getCurrentDifficultyAt(blockPosition()), net.minecraft.world.entity.MobSpawnType.MOB_SUMMONED, null, null);
            u.setTarget(getTarget()); sl.addFreshEntity(u); out.add(u);
            Fx.burst(sl, u.position().add(0, u.getBbHeight() * 0.5, 0), faction() == Faction.MACHINE ? Fx.MACHINE_HOT : Fx.YORHA, 6);
        }
        return out;
    }
    /** Colour of the light ribbon behind swung weapons. */
    public int trailColor() { return faction() == Faction.MACHINE ? 0xff5a30 : 0xffe6b0; }
    /** Display name used for boss bar; null = no boss bar. */
    @Nullable protected Component bossName() { return null; }

    @Override protected void defineSynchedData() {
        super.defineSynchedData();
        entityData.define(SKILL_ID, 0);
        entityData.define(FORM, 0);
    }
    public int getSkillId() { return entityData.get(SKILL_ID); }
    public void setSkillId(int id) { entityData.set(SKILL_ID, id); }
    public int getForm() { return entityData.get(FORM); }
    public void setForm(int f) { entityData.set(FORM, f); }

    public List<Skill> skills() { if (skills == null) skills = new ArrayList<>(createSkills()); return skills; }
    public @Nullable Skill skillById(int id) { for (Skill s : skills()) if (s.id == id) return s; return null; }
    public @Nullable Skill activeSkill() { return getSkillId() == 0 ? null : skillById(getSkillId()); }
    public boolean isCasting() { return getSkillId() != 0; }

    public void startSkill(Skill s) { skillTime = 0; setSkillId(s.id); }
    public void endSkill() {
        Skill s = activeSkill();
        if (s != null) cooldowns.put(s.id, (int) (s.cooldown * haste()));
        setSkillId(0); skillTime = 0;
    }
    public boolean onCooldown(Skill s) { return cooldowns.getOrDefault(s.id, 0) > 0; }

    @Override public void onSyncedDataUpdated(EntityDataAccessor<?> key) {
        super.onSyncedDataUpdated(key);
        if (SKILL_ID.equals(key)) skillTime = 0;
    }

    @Override public void tick() {
        super.tick();
        if (getSkillId() != 0) skillTime++;
    }

    @Override public void aiStep() {
        super.aiStep();
        if (!level().isClientSide) {
            cooldowns.replaceAll((k, v) -> Math.max(0, v - 1));
            if (bossBar != null) { bossBar.setProgress(getHealth() / getMaxHealth()); bossBar.setName(bossName()); }
            if (tickCount % 5 == 0 && !isCasting()) retarget();
            if (isAggressive() != (getTarget() != null)) { setAggressive(getTarget() != null); if (isAggressive() && faction() == Faction.MACHINE) onAlert(); }   // synced: machine eyes turn red
        } else if (isAlive() && !isInvisible()) ambient();
    }
    /** Client-side life signs around the body; battered machines smoke and spark. */
    protected void ambient() {
        if (faction() != Faction.MACHINE || getHealth() > getMaxHealth() * 0.4f) return;
        if (random.nextInt(3) == 0) mote(Fx.smoke(0x2a2826, 0.5f + getBbWidth() * 0.4f), 0.5, 1.0, 0.03);
        if (random.nextInt(8) == 0) for (int i = 0; i < 4; i++) mote(Fx.spark(0xffb040, 0.6f), 0.6, 0.9, 0.12);
    }
    /** Replaces the vanilla white puff left behind by a corpse: machines burn out, everyone else scatters into light. */
    @Override public void handleEntityEvent(byte id) {
        if (id != 60) { super.handleEntityEvent(id); return; }
        boolean m = faction() == Faction.MACHINE; int n = 10 + (int) (getBbWidth() * getBbHeight() * 5);
        for (int i = 0; i < Math.min(n, 90); i++) {
            if (!m) { mote(Fx.fade(0xffffff, 0xd8cfa8, 0.5f + random.nextFloat() * 0.5f), 0, 0.5, 0.12); continue; }
            if (i % 3 == 0) mote(Fx.smoke(0x24211f, 0.8f + getBbWidth() * 0.4f), 0, 0.6, 0.06);
            mote(Fx.spark(0xffa838, 0.7f), 0, 0.5, 0.3);
        }
    }
    /** One client particle at a random spot of the body between the given height fractions. */
    protected final void mote(net.minecraft.core.particles.ParticleOptions p, double lo, double hi, double speed) {
        double w = getBbWidth() * 0.55;
        level().addParticle(p, getX() + random.nextGaussian() * w * 0.6, getY() + getBbHeight() * (lo + random.nextDouble() * (hi - lo)), getZ() + random.nextGaussian() * w * 0.6,
                random.nextGaussian() * speed * 0.5, Math.abs(random.nextGaussian()) * speed, random.nextGaussian() * speed * 0.5);
    }

    @Override protected void registerGoals() {
        goalSelector.addGoal(0, new FloatGoal(this));
        goalSelector.addGoal(1, new NierCombatGoal(this));
        goalSelector.addGoal(5, new WaterAvoidingRandomStrollGoal(this, 0.8));
        goalSelector.addGoal(6, new LookAtPlayerGoal(this, Player.class, 8f));
        goalSelector.addGoal(7, new RandomLookAroundGoal(this));
        targetSelector.addGoal(1, new HurtByTargetGoal(this, NierUnit.class).setAlertOthers());
        targetSelector.addGoal(2, new NearestAttackableTargetGoal<>(this, LivingEntity.class, 10, true, false, this::isEnemy));
    }

    // ---- audio / death feedback (machines clang, androids use the player voice) ----
    @Override protected net.minecraft.sounds.SoundEvent getHurtSound(net.minecraft.world.damagesource.DamageSource s) {
        return faction() == Faction.MACHINE ? Snd.MACHINE_HURT : net.minecraft.sounds.SoundEvents.PLAYER_HURT;
    }
    @Override protected net.minecraft.sounds.SoundEvent getDeathSound() {
        return faction() == Faction.MACHINE ? Snd.MACHINE_DEATH : net.minecraft.sounds.SoundEvents.PLAYER_DEATH;
    }
    @Override protected void playStepSound(net.minecraft.core.BlockPos pos, net.minecraft.world.level.block.state.BlockState st) {
        if (faction() == Faction.MACHINE) playSound(getBbHeight() > 4 ? Snd.GIANT_STEP : Snd.MACHINE_STEP, Math.min(1f, 0.15f + getBbHeight() * 0.12f), 1.35f - Math.min(0.6f, getBbHeight() * 0.08f));
        else super.playStepSound(pos, st);
    }
    @Override public float getVoicePitch() { return faction() == Faction.MACHINE ? 1.5f - Math.min(0.7f, getBbHeight() * 0.12f) : super.getVoicePitch(); }
    /** A machine just picked a fight. */
    protected void onAlert() { playSound(Snd.MACHINE_ALERT, 0.7f, getVoicePitch()); }
    public final boolean isBoss() { return bossName() != null; }

    /** Extra lives (Goose, Jack...): on lethal damage the unit stands back up at half health. */
    protected int revives() { return 0; }
    private int revivesUsed;
    @Override public void die(net.minecraft.world.damagesource.DamageSource src) {
        if (!level().isClientSide && revivesUsed < revives() && !src.is(net.minecraft.tags.DamageTypeTags.BYPASSES_INVULNERABILITY)) {
            revivesUsed++; setHealth(getMaxHealth() * 0.5f); setForm(getForm());
            net.minecraft.world.phys.Vec3 c = position().add(0, getBbHeight() * 0.5, 0);
            Fx.burst(level(), c, 0xffd040, 30); Fx.pillar(level(), position(), getBbHeight() + 2, getBbWidth() * 0.4, 0xffd040);
            playSound(Snd.REVIVE, 1.5f, 0.7f);
            return;
        }
        if (!level().isClientSide) {
            net.minecraft.world.phys.Vec3 c = position().add(0, getBbHeight() * 0.5, 0);
            int rgb = faction() == Faction.MACHINE ? Fx.MACHINE_HOT : Fx.YORHA;
            Fx.burst(level(), c, rgb, 18 + (int) (getBbHeight() * 6));
            Fx.shock(level(), position(), 1.2 + getBbWidth(), rgb);
            if (level() instanceof net.minecraft.server.level.ServerLevel sl) {
                Fx.send(sl, net.minecraft.core.particles.ParticleTypes.LARGE_SMOKE, c.x, c.y, c.z, 12, getBbWidth() * 0.4, getBbHeight() * 0.3, getBbWidth() * 0.4, 0.03);
                if (getBbHeight() > 3) Fx.send(sl, net.minecraft.core.particles.ParticleTypes.EXPLOSION_EMITTER, c.x, c.y, c.z, 1, 0, 0, 0, 0);
            }
        }
        super.die(src);
    }
    @Override protected void dropCustomDeathLoot(net.minecraft.world.damagesource.DamageSource src, int looting, boolean recent) {
        super.dropCustomDeathLoot(src, looting, recent);
        net.minecraft.util.RandomSource r = getRandom();
        boolean boss = bossName() != null;
        if (faction() == Faction.MACHINE) {
            spawnAtLocation(new net.minecraft.world.item.ItemStack(net.minecraft.world.item.Items.IRON_NUGGET, 1 + r.nextInt(3 + looting) + (int) (getMaxHealth() / 40)));
            if (r.nextInt(4) == 0) spawnAtLocation(new net.minecraft.world.item.ItemStack(net.minecraft.world.item.Items.COPPER_INGOT, 1 + r.nextInt(2)));
            if (r.nextInt(8) == 0) spawnAtLocation(new net.minecraft.world.item.ItemStack(net.minecraft.world.item.Items.REDSTONE, 1 + r.nextInt(3)));
        } else if (r.nextInt(3) == 0) spawnAtLocation(new net.minecraft.world.item.ItemStack(net.minecraft.world.item.Items.GOLD_NUGGET, 1 + r.nextInt(3)));
        if (faction() == Faction.MACHINE && (boss || r.nextInt(6) == 0)) spawnAtLocation(new net.minecraft.world.item.ItemStack(com.nier.automata.NierAutomata.MACHINE_CORE.get(), boss ? 3 + r.nextInt(3) : 1));
        if (boss) {
            spawnAtLocation(new net.minecraft.world.item.ItemStack(net.minecraft.world.item.Items.IRON_INGOT, 6 + r.nextInt(8)));
            spawnAtLocation(new net.minecraft.world.item.ItemStack(net.minecraft.world.item.Items.DIAMOND, 1 + r.nextInt(3)));
            if (r.nextInt(3) == 0) spawnAtLocation(new net.minecraft.world.item.ItemStack(net.minecraft.world.item.Items.NETHERITE_SCRAP, 1));
        }
    }

    /** Turn the whole body (not just the head) toward e by at most maxStep degrees this tick, so skills aimed along getYRot() really hit the target. */
    public void faceTarget(LivingEntity e, float maxStep) {
        double dx = e.getX() - getX(), dz = e.getZ() - getZ();
        if (dx * dx + dz * dz < 1e-4) return;
        float want = (float) (net.minecraft.util.Mth.atan2(dz, dx) * (180 / Math.PI)) - 90f;
        float yaw = net.minecraft.util.Mth.approachDegrees(getYRot(), want, maxStep);
        setYRot(yaw); yBodyRot = yaw; yHeadRot = yaw;
    }

    /** Switch to whoever is actually hurting us / is closest, so a unit never keeps chasing a far target while being beaten. */
    private void retarget() {
        LivingEntity t = getTarget();
        LivingEntity atk = getLastHurtByMob();
        boolean far = t == null || !t.isAlive() || distanceToSqr(t) > 36;
        if (atk != null && atk.isAlive() && atk != t && tickCount - getLastHurtByMobTimestamp() < 60 && canAttack(atk)
                && (far || distanceToSqr(atk) < distanceToSqr(t))) { setTarget(atk); return; }
        if (far) {
            LivingEntity best = null; double bd = 49;
            for (LivingEntity e : level().getEntitiesOfClass(LivingEntity.class, getBoundingBox().inflate(7), e -> e != this && e.isAlive() && isEnemy(e) && canAttack(e) && hasLineOfSight(e))) {
                double d = distanceToSqr(e); if (d < bd) { bd = d; best = e; }
            }
            if (best != null && best != t) setTarget(best);
        }
    }

    public boolean isEnemy(LivingEntity e) {
        if (e instanceof NierUnit n) return n.faction() != faction();
        if (e instanceof Player p) return faction() == Faction.MACHINE && !p.isCreative() && !p.isSpectator();
        return e instanceof Mob;
    }
    @Override public boolean isAlliedTo(Entity e) {
        return (e instanceof NierUnit n && n.faction() == faction()) || super.isAlliedTo(e);
    }
    @Override public boolean canAttack(LivingEntity e) { return !isAlliedTo(e) && super.canAttack(e); }

    // ---- boss bar ----
    @Override public void startSeenByPlayer(ServerPlayer p) {
        super.startSeenByPlayer(p);
        Component n = bossName();
        if (n != null) {
            if (bossBar == null) bossBar = new ServerBossEvent(n, BossEvent.BossBarColor.WHITE, BossEvent.BossBarOverlay.PROGRESS);
            bossBar.addPlayer(p);
        }
    }
    @Override public void stopSeenByPlayer(ServerPlayer p) { super.stopSeenByPlayer(p); if (bossBar != null) bossBar.removePlayer(p); }

    @Override public void addAdditionalSaveData(CompoundTag t) { super.addAdditionalSaveData(t); t.putInt("Form", getForm()); t.putInt("RevivesUsed", revivesUsed); }
    @Override public void readAdditionalSaveData(CompoundTag t) { super.readAdditionalSaveData(t); setForm(t.getInt("Form")); revivesUsed = t.getInt("RevivesUsed"); }

    // package-private hooks for the goal
    @Nullable Skill pickForced() { return forcedSkill(); }
}
