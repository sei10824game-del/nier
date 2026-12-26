package com.nier.automata.unit.machine;

import net.minecraft.world.phys.Vec3;
import com.nier.automata.core.Snd;
import com.nier.automata.core.Fx;
import com.nier.automata.core.NierUnit;
import com.nier.automata.core.Skill;
import java.util.ArrayList;
import java.util.List;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.level.Level;

/** Monster Type: hunched bipedal predator with a hinged jaw and claws - bite, claw rake, pounce. */
public class MonsterUnit extends MachineUnit {
    public static final int BITE = 1, CLAWS = 2, POUNCE = 3, TAIL = 4;

    public MonsterUnit(EntityType<? extends NierUnit> t, Level l, MachineVariant v) { super(t, l, v); }
    @Override public double preferredRange() { return 2.2 * v.scale(); }

    @Override protected List<Skill> createSkills() {
        final float s = v.scale();
        List<Skill> l = new ArrayList<>();
        l.add(new Skill(BITE, "Crushing Bite", 30, 50, 0, 3.6 * s, (u, t, k) -> {
            if (k == 12) { dash(0.5); sound(Snd.HIT, 1f, 0.8f); }
            if (k == 14) { swing(3.4 * s, 90, dmg(1.9), 0.9, true); Fx.burst(level(), at(2.2 * s, 1.2 * s, 0), Fx.MACHINE, 6); }
        }).weight(3));
        l.add(new Skill(CLAWS, "Claw Rake", 32, 40, 0, 3.4 * s, (u, t, k) -> {
            if (k == 9 || k == 17) { swing(3.2 * s, 130, dmg(1.3), 0.6, false); hit.clear(); sound(Snd.SLASH, 1f, 0.8f); }
        }).weight(3));
        l.add(new Skill(POUNCE, "Pounce", 38, 80, 3 * s, 10 * s, (u, t, k) -> {
            if (k == 12) { leap(targetPos(t), 12, 0.65); sound(Snd.ROAR, 0.8f, 1.1f); }
            if (k >= 14 && k < 26) swing(2.6 * s, 160, dmg(1.2), 0.6, true);
            if (!landed && k >= 18 && onGround()) { landed = true; area(position(), 2.8 * s, dmg(1.6), 1.0, true); dust(position(), 20, 0.7 * s); Fx.shock(level(), position(), 2.5 * s, Fx.MACHINE_HOT); }
        }).weight(2));
        if (v.id().equals("machine_monster_type")) {   // wiki: enhanced projectiles and a laser from the mouth, "Shin Godzilla" style
            l.add(new Skill(24, "Atomic Breath", 72, 130, 3, 22, (u, t, k) -> {
                if (k == 0) lockYaw = t == null ? getYRot() : yawTo(t.position()) - 24;
                face(lockYaw); Vec3 mouth = at(1.3 * s, 0.95 * s, 0);
                if (k == 4) sound(Snd.CHARGE, 2f, 0.7f);
                if (k < 22 && k % 2 == 0) fx(CHARGE_FX, mouth, 4, 0.3, 0);
                if (k >= 22 && k <= 60) { lockYaw += 48f / 38; Vec3 end = beam(mouth, fwd(lockYaw).add(0, -0.12, 0), 20, dmg(0.7), k); if (k % 3 == 0) fx(ParticleTypes.FLAME, end, 6, 0.4, 0.05); if (k % 6 == 0) sound(Snd.HUM, 2f, 0.7f); }
            }).weight(4).noTurn());
            l.add(new Skill(25, "Orb Spray", 40, 70, 4, 20, (u, t, k) -> {
                if (k >= 12 && k <= 30 && k % 3 == 0) { shoot(at(1.3 * s, 0.95 * s, 0), targetPos(t).add(random.nextGaussian(), random.nextGaussian() * 0.4, random.nextGaussian()), 0.55, k % 2 == 0 ? MachineShot.Kind.HARD_ORB : MachineShot.Kind.ORB, dmg(0.5)); sound(Snd.SHOT, 0.6f, 1.2f); }
            }).weight(3));
        }
        if (v.id().equals("machine_hook")) {
            // wiki: telegraphs shockwave by raising an arm (long windup, double-jump over the ring); fires energy orbs at Nier
            l.add(new Skill(TAIL, "Leg Shockwave", 46, 60, 0, 6 * s, (u, t, k) -> {
                if (k == 8) sound(Snd.ROAR, 1f, 0.6f);
                if (k == 24) { dust(position(), 25, 0.9 * s); Fx.shock(level(), position(), 6 * s, Fx.MACHINE_HOT); }
                if (k >= 24 && k <= 34) ring(position(), (k - 23) * 0.6 * s, dmg(1.3));
            }).weight(3));
            l.add(new Skill(5, "Orb Barrage", 40, 90, 4, 18, (u, t, k) -> {
                if (k >= 10 && k <= 30 && k % 4 == 2) {
                    shoot(at(1.0 * s, 2.0 * s, 0), targetPos(t), 0.5, k % 8 == 2 ? MachineShot.Kind.HARD_ORB : MachineShot.Kind.ORB, dmg(0.6));
                    sound(Snd.SHOT, 0.5f, 1.5f); }
            }).weight(3));
        }
        if (v.id().equals("machine_jack")) {   // wiki: ground punch (double-jump it), chained dark orbs, earthquakes
            l.add(new Skill(20, "Ground Punch", 44, 60, 0, 8 * s, (u, t, k) -> {
                if (k == 22) { dust(position(), 30, 1.2 * s); sound(Snd.EXPLODE, 1f, 0.6f); }
                if (k >= 22 && k <= 34) ring(position(), (k - 21) * 0.7 * s, dmg(1.4));
            }).weight(3));
            l.add(new Skill(21, "Chained Dark Orbs", 46, 90, 4, 20, (u, t, k) -> {
                if (k >= 12 && k <= 30 && k % 3 == 0) { shoot(at(1.2 * s, 2.4 * s, 0), targetPos(t), 0.45, MachineShot.Kind.ORB, dmg(0.7)); sound(Snd.SHOT, 0.6f, 0.7f); }
            }).weight(2));
        }
        if (v.id().equals("machine_mourning_mother")) {   // wiki: attacks with Song, Light element
            l.add(new Skill(22, "Song: Salvation & Ruin", 60, 120, 0, 9, (u, t, k) -> {
                if (k >= 20 && k % 8 == 4) { ring(position(), (k - 18) * 0.35, dmg(1.0)); hit.clear(); sound(Snd.CHIME, 2f, 0.6f); }
            }).weight(2));
            l.add(new Skill(23, "Song: Enlightenment", 50, 100, 4, 22, (u, t, k) -> {
                if (k >= 14 && k <= 38 && k % 4 == 2) { shoot(at(0, 3 * s, 0), targetPos(t), 0.5, MachineShot.Kind.HARD_ORB, dmg(0.7)); sound(Snd.CHIME, 1.5f, 1.4f); }
            }).weight(2));
        }
        return l;
    }
}
