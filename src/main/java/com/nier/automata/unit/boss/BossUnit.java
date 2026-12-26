package com.nier.automata.unit.boss;

import net.minecraft.world.phys.Vec3;
import com.nier.automata.core.Faction;
import com.nier.automata.core.NierUnit;
import com.nier.automata.core.Skill;
import java.util.ArrayList;
import java.util.List;
import javax.annotation.Nullable;
import net.minecraft.network.chat.Component;
import net.minecraft.world.damagesource.DamageSource;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.level.Level;

/** Shared base of the machine bosses: boss bar, HP-threshold form changes (invulnerable while transforming), no fall damage. */
public abstract class BossUnit extends NierUnit {
    private record Phase(float hp, int form, Skill skill) {}
    private final List<Phase> phases = new ArrayList<>();

    protected BossUnit(EntityType<? extends NierUnit> type, Level level) {
        super(type, level);
        xpReward = 200;
        setPersistenceRequired();
    }

    @Override public Faction faction() { return Faction.MACHINE; }
    @Override protected Component bossName() { return getType().getDescription(); }

    /** Registers a transformation: when HP <= hp*max and form < form, the skill is forced. Returns the skill (never picked randomly). */
    protected Skill phase(float hp, int form, Skill s) { phases.add(new Phase(hp, form, s)); return s.noTarget().noTurn().when(u -> false); }

    @Override @Nullable protected Skill forcedSkill() {
        if (isCasting()) return null;
        for (Phase p : phases) if (getForm() < p.form && getHealth() <= getMaxHealth() * p.hp) return p.skill;
        return null;
    }

    private boolean transforming() {
        Skill a = activeSkill();
        if (a == null) return false;
        for (Phase p : phases) if (p.skill == a) return true;
        return false;
    }

    private int held = -1;
    /** Finisher of Adam and Eve: two arms of light shoot out (12..18), catch whoever is in front, lift him up and slam him down (42). */
    protected static void energyArms(NierUnit n, int k, int rgb) {
        BossUnit u = (BossUnit) n; Vec3 f = BossFx.fwd(u), side = f.yRot((float) Math.PI / 2).scale(0.6), sh = u.position().add(0, u.getBbHeight() * 0.7, 0);
        if (k == 0) u.held = -1;
        if (k < 12) for (int s = -1; s <= 1; s += 2) BossFx.puff(u, sh.add(side.scale(s)).add(f.scale(0.4)), BossFx.dust(rgb, 1.4f), 2, 0.12);
        if (k == 12) BossFx.sound(u, com.nier.automata.core.Snd.HUM, 2, 1.6f);
        Vec3 hand = null;
        if (k >= 12 && k <= 18 && u.held < 0) {
            double len = 1.5 * (k - 10); hand = sh.add(f.scale(len)).add(0, -0.3, 0);
            for (var e : u.level().getEntitiesOfClass(net.minecraft.world.entity.LivingEntity.class, u.getBoundingBox().inflate(len), e -> BossFx.foe(u, e) && e.getBbHeight() < 5)) {
                Vec3 d = e.position().subtract(u.position()); if (d.horizontalDistance() < len + 0.8 && d.multiply(1, 0, 1).normalize().dot(f) > 0.86) { u.held = e.getId(); BossFx.sound(u, com.nier.automata.core.Snd.HIT, 1.5f, 0.6f); break; }
            }
        }
        if (u.held >= 0 && k <= 42 && u.level().getEntity(u.held) instanceof net.minecraft.world.entity.LivingEntity e && e.isAlive()) {
            double up = k > 38 ? 3.4 * (42 - k) / 4 : 0.4 + 3 * Math.min(1, Math.max(0, k - 18) / 12.0);
            Vec3 want = BossFx.at(u, 2.6, up), p = e.position().lerp(want, k > 38 ? 1 : 0.4); e.teleportTo(p.x, p.y, p.z); e.setDeltaMovement(Vec3.ZERO); e.fallDistance = 0;
            hand = e.position().add(0, e.getBbHeight() * 0.55, 0);
            if (k == 24 || k == 32) e.hurt(u.damageSources().mobAttack(u), BossFx.atk(u) * 0.3f);
            if (k == 42) { e.invulnerableTime = 0; e.hurt(u.damageSources().mobAttack(u), BossFx.atk(u) * 2f); BossFx.blast(u, e.position(), 3, 0.5f, 1.5, true); com.nier.automata.core.Fx.shock(u.level(), e.position(), 4, rgb); BossFx.sound(u, com.nier.automata.core.Snd.EXPLODE, 1.5f, 0.6f); }
        }
        if (hand != null) for (int s = -1; s <= 1; s += 2) com.nier.automata.core.Fx.beam(u.level(), sh.add(side.scale(s)), hand.add(side.scale(s * 0.5)), rgb, 0.11);
    }

    /** Damage multiplier taken (override for armoured phases). */
    protected float damageTakenMult() { return 1f; }

    @Override public boolean hurt(DamageSource src, float amount) {
        if (transforming() && !src.is(net.minecraft.tags.DamageTypeTags.BYPASSES_INVULNERABILITY)) return false;
        return super.hurt(src, amount * damageTakenMult());
    }

    @Override public boolean causeFallDamage(float d, float m, DamageSource s) { return false; }
    @Override public boolean removeWhenFarAway(double d) { return false; }
}
