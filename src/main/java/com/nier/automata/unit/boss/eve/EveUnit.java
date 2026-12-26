package com.nier.automata.unit.boss.eve;

import com.nier.automata.unit.boss.BossOrb;
import net.minecraft.util.Mth;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.level.block.Block;
import java.util.ArrayList;
import com.nier.automata.core.Shot;
import com.nier.automata.core.Fx;
import net.minecraft.world.damagesource.DamageSource;
import com.nier.automata.core.Snd;
import com.nier.automata.core.Skill;
import com.nier.automata.unit.boss.BossFx;
import com.nier.automata.unit.boss.BossUnit;
import java.util.List;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.level.Level;
import net.minecraft.world.phys.Vec3;

/**
 * Eve - the younger network brother, a brawler. Fist combos, ground pound, charging rush, spinning steel pipes,
 * meteor leap. At 50% HP: Eve's Rage -> form 1 (glowing) adding radial energy barrages and rotating chain beams.
 */
public class EveUnit extends BossUnit {
    public static final int FISTS = 1, POUND = 2, RUSH = 3, PIPE_STORM = 4, LEAP = 5, RAGE = 6, BARRAGE = 7, CHAIN_BEAMS = 8, SCRAP = 9, PLATFORM = 10, ENERGY_ARMS = 11;
    static final int RED = 0xff3020, GOLD = 0xffc040;
    private Vec3 lockDir = Vec3.ZERO;

    public EveUnit(EntityType<? extends EveUnit> t, Level l) { super(t, l); }

    @Override public double preferredRange() { return 2.5; }
    @Override public boolean isPushable() { return false; }

    // ---- telekinesis: machinery torn loose, held in the air and hurled; enough damage breaks his focus ----
    private static final Block[] MACHINERY = {Blocks.BLAST_FURNACE, Blocks.PISTON, Blocks.IRON_BLOCK, Blocks.ANVIL, Blocks.DISPENSER, Blocks.IRON_TRAPDOOR};
    private final List<BossOrb> junk = new ArrayList<>(), deck = new ArrayList<>();
    private float focus;
    private double floor;
    private boolean landed;
    private BossOrb tear(BlockState b, Vec3 at, float size) {
        BossOrb o = BossFx.orb(this, at, Vec3.ZERO, 0.9f, Block.getId(b), size, BossOrb.STRAIGHT, 220).look(Shot.SCRAP);
        BossFx.puff(this, at, BossFx.dust(GOLD, 1.2f), 4, 0.3); return o;
    }
    private BlockState machinery() { return MACHINERY[random.nextInt(MACHINERY.length)].defaultBlockState(); }
    private void letGo() { for (BossOrb o : junk) o.drop(); for (BossOrb o : deck) o.drop(); junk.clear(); deck.clear(); setNoGravity(false); }
    @Override public void endSkill() { super.endSkill(); letGo(); }
    @Override public boolean hurt(DamageSource src, float amount) {
        boolean r = super.hurt(src, amount);
        if (r && !level().isClientSide && (getSkillId() == SCRAP || getSkillId() == PLATFORM) && (focus += amount) > getMaxHealth() * 0.05f) {
            endSkill(); Fx.burst(level(), position().add(0, 1.2, 0), GOLD, 20); playSound(Snd.GUARD, 1.5f, 0.7f);
        }
        return r;
    }

    private boolean rage() { return getForm() == 1; }

    @Override protected List<Skill> createSkills() {
        return List.of(
            new Skill(FISTS, "Hammer Fists", 30, 40, 0, 4.5, (u, t, k) -> {
                if (k == 6 || k == 13 || k == 21) BossFx.lunge(u, BossFx.toward(u, t), 0.35, 0);
                if (k == 8 || k == 15) { BossFx.arc(u, 3.2, 60, 0.9f, 0.5); BossFx.sound(u, Snd.SLASH_HEAVY, 1, 1.1f); }
                if (k == 24) { BossFx.arc(u, 3.5, 70, 1.5f, 1.8); BossFx.sound(u, Snd.HIT, 1, 0.6f);
                    BossFx.puff(u, BossFx.at(u, 2, 1.2), ParticleTypes.CRIT, 15, 0.4); }
            }).weight(4),
            new Skill(POUND, "Ground Pound", 34, 90, 0, 7, (u, t, k) -> {
                if (k == 6) BossFx.lunge(u, Vec3.ZERO, 0, 0.55);
                if (k == 18) {
                    BossFx.blast(u, u.position(), 5.5, 1.6f, 1.5, true);
                    BossFx.sound(u, Snd.EXPLODE, 1.5f, 0.6f);
                    BossFx.orbRing(u, u.position().add(0, 0.5, 0), ((EveUnit) u).rage() ? 16 : 10, 0.45, 0, 0.5f, RED);
                }
            }).weight(3),
            new Skill(RUSH, "Charging Rush", 30, 80, 4, 16, (u, t, k) -> {
                if (k == 7) lockDir = BossFx.toward(u, t);
                if (k >= 8 && k <= 20) {
                    BossFx.lunge(u, lockDir, 1.1, 0);
                    if (k % 3 == 2) BossFx.arc(u, 2.2, 75, 0.9f, 2.0);
                    BossFx.puff(u, u.position().add(0, 0.2, 0), ParticleTypes.CLOUD, 3, 0.3);
                }
                if (k == 8) BossFx.sound(u, Snd.ROAR, 1, 1.2f);
            }).weight(2).noTurn(),
            new Skill(PIPE_STORM, "Pipe Storm", 50, 120, 0, 6, (u, t, k) -> {
                if (k >= 10 && k <= 40 && k % 5 == 0) {
                    BossFx.blast(u, u.position().add(0, 1, 0), 4.5, 0.6f, 1.0, false);
                    BossFx.ring(u, u.position().add(0, 1.4, 0), 4, ParticleTypes.SWEEP_ATTACK, 8);
                    BossFx.sound(u, Snd.SLASH, 1, 0.7f + k * 0.01f);
                }
                if (k >= 10 && k <= 40 && t != null) BossFx.lunge(u, BossFx.toward(u, t), 0.12, 0);
            }).weight(2),
            new Skill(LEAP, "Meteor Leap", 40, 120, 5, 20, (u, t, k) -> {
                if (k == 8 && t != null) {
                    Vec3 d = t.position().subtract(u.position());
                    u.setDeltaMovement(d.x / 20, 1.0, d.z / 20); u.hurtMarked = true;
                    BossFx.sound(u, Snd.ROAR, 1, 0.9f);
                }
                if (k == 22 && t != null) BossFx.warn(u, t.position(), 4, RED);
                if (k == 26) BossFx.lunge(u, Vec3.ZERO, 0, -1.4);
                if (k == 29) { BossFx.blast(u, u.position(), 4.5, 1.8f, 1.8, true); BossFx.sound(u, Snd.EXPLODE, 2, 0.5f); }
            }).weight(2).noTurn(),
            phase(0.5f, 1, new Skill(RAGE, "Eve's Rage", 50, 0, 0, 99, (u, t, k) -> {
                if (k < 30 && k % 3 == 0) BossFx.puff(u, u.position().add(0, 1.2, 0), BossFx.dust(RED, 2f), 20, 0.8);
                if (k == 10) BossFx.sound(u, Snd.ROAR, 2, 0.5f);
                if (k == 30) { u.setForm(1); BossFx.blast(u, u.position(), 6, 1.2f, 2.5, true); BossFx.sound(u, Snd.EXPLODE_BIG, 1, 1.1f); }
            })),
            new Skill(BARRAGE, "Rage Barrage", 44, 80, 0, 24, (u, t, k) -> {
                if (k >= 12 && k <= 36 && k % 8 == 4) {
                    BossFx.orbRing(u, u.position().add(0, 1.4, 0), 14, 0.42, k * 0.11, 0.6f, k % 16 == 4 ? RED : GOLD);
                    BossFx.sound(u, Snd.SHOT, 1, 0.8f);
                }
            }).forms(1, 1).weight(3),
            new Skill(CHAIN_BEAMS, "Chain Beams", 50, 140, 0, 12, (u, t, k) -> {
                if (k == 12) BossFx.sound(u, Snd.CHIME, 2, 1.4f);
                if (k >= 14 && k <= 44) {
                    double base = (k - 14) * 0.09;
                    for (int i = 0; i < 4; i++) {
                        Vec3 dir = new Vec3(Math.cos(base + i * Math.PI / 2), 0, Math.sin(base + i * Math.PI / 2));
                        BossFx.beam(u, u.position().add(0, 1.2, 0).add(dir.scale(0.8)), dir, 10, 0.5, k % 2 == 0 ? 0.25f : 0f, BossFx.dust(RED, 1.8f));
                    }
                }
            }).forms(1, 1).noTurn().weight(2),
            new Skill(SCRAP, "Scrap Levitation", 66, 130, 4, 24, (u, t, k) -> {
                EveUnit e = (EveUnit) u; int n = 6;
                if (k == 0) { e.focus = 0; BossFx.sound(u, Snd.HUM, 2, 0.6f); }
                if (k >= 6 && k < 6 + n * 2 && k % 2 == 0) { double a = k * 1.1; e.junk.add(e.tear(e.machinery(), u.position().add(Math.cos(a) * 2.6, 1, Math.sin(a) * 2.6), 0.55f)); }
                for (int i = 0; i < e.junk.size(); i++) {
                    BossOrb o = e.junk.get(i); int go = 32 + i * 5; double a = k * 0.13 + i * Math.PI * 2 / n;
                    if (k < go) o.setDeltaMovement(u.position().add(Math.cos(a) * 2.6, 2.6 + Math.sin(k * 0.2 + i) * 0.25, Math.sin(a) * 2.6).subtract(o.position()).scale(0.4));
                    else if (k == go) { o.setDeltaMovement((t == null ? BossFx.fwd(u) : t.getEyePosition().subtract(o.position()).normalize()).scale(1.05)); BossFx.sound(u, Snd.EVADE, 1.2f, 0.6f); }
                }
            }).weight(3),
            // half health: rides a slab of torn up ground and bombards from above, then drops back on the target
            new Skill(PLATFORM, "Floating Platform", 134, 420, 0, 30, (u, t, k) -> {
                EveUnit e = (EveUnit) u;
                if (k == 0) {
                    e.focus = 0; e.landed = false; e.floor = u.getY(); u.setNoGravity(true); BossFx.sound(u, Snd.QUAKE, 2, 0.7f);
                    BlockState g = u.level().getBlockState(u.blockPosition().below()); if (g.isAir()) g = Blocks.STONE_BRICKS.defaultBlockState();
                    for (int i = 0; i < 7; i++) e.deck.add(e.tear(g, u.position().add(0, 0.6, 0), 0.62f));
                }
                if (k < 108) {
                    u.setDeltaMovement(0, Mth.clamp((e.floor + 6.5 - u.getY()) * 0.1, -0.2, 0.3), 0);
                    for (int i = 0; i < e.deck.size(); i++) { double a = i * Math.PI / 3 + k * 0.01; Vec3 at = u.position().add(i == 6 ? 0 : Math.cos(a), -0.9, i == 6 ? 0 : Math.sin(a)); BossOrb o = e.deck.get(i); o.setDeltaMovement(at.add(u.getDeltaMovement()).subtract(o.position())); }
                }
                if (k >= 34 && k <= 98 && k % 9 == 7 && t != null) {
                    Vec3 from = u.position().add(BossFx.fwd(u).yRot(k % 2 == 0 ? 1.2f : -1.2f).scale(1.8)).add(0, 1.6, 0); BossOrb o = e.tear(e.machinery(), from, 0.7f);
                    o.setDeltaMovement(t.getEyePosition().subtract(from).normalize().scale(0.85)); BossFx.sound(u, Snd.EVADE, 1.2f, 0.7f);
                }
                if (k == 108) { for (BossOrb o : e.deck) o.drop(); e.deck.clear(); if (t != null) { BossFx.warn(u, t.position(), 4, RED); Vec3 d = t.position().subtract(u.position()); u.setDeltaMovement(d.x / 9, -0.7, d.z / 9); u.hurtMarked = true; } u.setNoGravity(false); }
                if (k > 110 && !e.landed && (u.onGround() || k == 128)) { e.landed = true; BossFx.blast(u, u.position(), 4.5, 1.6f, 1.8, true); Fx.shock(u.level(), u.position(), 5, RED); BossFx.sound(u, Snd.EXPLODE, 2, 0.5f); }
            }).when(u -> u.getHealth() < u.getMaxHealth() * 0.6f).weight(3),
            new Skill(ENERGY_ARMS, "Energy Arms", 54, 220, 2, 9, (u, t, k) -> energyArms(u, k, GOLD)).weight(2)
        );
    }
}
