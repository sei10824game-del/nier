package com.nier.automata.core;

import com.nier.automata.NierAutomata;
import java.util.ArrayList;
import java.util.List;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.sounds.SoundEvent;
import net.minecraftforge.registries.ForgeRegistries;
import net.minecraftforge.registries.RegisterEvent;

/** All sounds of the mod; the files and sounds.json are synthesised by tools/gen_snd.py, constant = file name in upper case. */
public final class Snd {
    private Snd() {}
    private static final List<SoundEvent> ALL = new ArrayList<>();
    public static final SoundEvent SLASH = s("slash");
    public static final SoundEvent SLASH_HEAVY = s("slash_heavy");
    public static final SoundEvent THRUST = s("thrust");
    public static final SoundEvent HIT = s("hit");
    public static final SoundEvent EXPLODE = s("explode");
    public static final SoundEvent EXPLODE_BIG = s("explode_big");
    public static final SoundEvent SHOT = s("shot");
    public static final SoundEvent GUN = s("gun");
    public static final SoundEvent CANNON = s("cannon");
    public static final SoundEvent MISSILE = s("missile");
    public static final SoundEvent CHARGE = s("charge");
    public static final SoundEvent BEAM = s("beam");
    public static final SoundEvent HUM = s("hum");
    public static final SoundEvent SPELL = s("spell");
    public static final SoundEvent CHIME = s("chime");
    public static final SoundEvent QUAKE = s("quake");
    public static final SoundEvent CLANG = s("clang");
    public static final SoundEvent MACHINE_STEP = s("machine_step");
    public static final SoundEvent GIANT_STEP = s("giant_step");
    public static final SoundEvent MACHINE_IDLE = s("machine_idle");
    public static final SoundEvent MACHINE_HURT = s("machine_hurt");
    public static final SoundEvent MACHINE_DEATH = s("machine_death");
    public static final SoundEvent ROAR = s("machine_roar");
    public static final SoundEvent MACHINE_ALERT = s("machine_alert");
    public static final SoundEvent SHADE_IDLE = s("shade_idle");
    public static final SoundEvent SHADE_ROAR = s("shade_roar");
    public static final SoundEvent SHADE_HURT = s("shade_hurt");
    public static final SoundEvent SHADE_DEATH = s("shade_death");
    public static final SoundEvent EVADE = s("evade");
    public static final SoundEvent GUARD = s("guard");
    public static final SoundEvent DRILL = s("drill");
    public static final SoundEvent PRIME = s("prime");
    public static final SoundEvent GLITCH = s("glitch");
    public static final SoundEvent SERVO = s("servo");
    public static final SoundEvent REVIVE = s("revive");
    public static final SoundEvent BOSS_MACHINE = s("boss_machine");
    public static final SoundEvent BOSS_REPLICANT = s("boss_replicant");
    public static final SoundEvent BOSS_ANDROID = s("boss_android");
    public static final SoundEvent BOSS_COLOSSUS = s("boss_colossus");

    private static SoundEvent s(String n) { SoundEvent e = SoundEvent.createVariableRangeEvent(new ResourceLocation(NierAutomata.MODID, n)); ALL.add(e); return e; }
    public static void register(RegisterEvent e) { e.register(ForgeRegistries.Keys.SOUND_EVENTS, h -> ALL.forEach(x -> h.register(x.getLocation(), x))); }
}
