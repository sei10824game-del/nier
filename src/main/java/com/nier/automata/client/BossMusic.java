package com.nier.automata.client;

import com.nier.automata.core.Faction;
import com.nier.automata.core.NierUnit;
import com.nier.automata.core.Snd;
import com.nier.automata.unit.machine.MachineUnit;
import net.minecraft.client.Minecraft;
import net.minecraft.client.resources.sounds.AbstractTickableSoundInstance;
import net.minecraft.sounds.SoundEvent;
import net.minecraft.sounds.SoundSource;
import net.minecraft.util.RandomSource;

/** Seamlessly looping boss track that fades in with the nearest fighting boss and fades out when the fight ends. */
final class BossMusic extends AbstractTickableSoundInstance {
    private static BossMusic now;
    private static int quiet;
    private final SoundEvent track;
    private boolean wanted = true;

    private BossMusic(SoundEvent s) { super(s, SoundSource.MUSIC, RandomSource.create()); track = s; looping = true; delay = 0; volume = 0.02f; relative = true; attenuation = Attenuation.NONE; }

    /** Called every client tick with the boss to score (null = none); a short lull does not stop the music. */
    static void tick(NierUnit boss) {
        Minecraft mc = Minecraft.getInstance();
        if (boss == null) { if (now != null && ++quiet > 60) { now.wanted = false; now = null; } return; }
        quiet = 0; mc.getMusicManager().stopPlaying();
        if (now != null && !now.isStopped() && (now.track == trackOf(boss) || mc.getSoundManager().isActive(now))) return;   // never swaps songs mid-fight
        now = new BossMusic(trackOf(boss)); mc.getSoundManager().play(now);
    }
    private static SoundEvent trackOf(NierUnit u) {
        if (u.faction() == Faction.MACHINE && u.getBbHeight() > 6) return Snd.BOSS_COLOSSUS;
        if (u instanceof MachineUnit m) return m.replicant() ? Snd.BOSS_REPLICANT : Snd.BOSS_MACHINE;
        return u.faction() == Faction.MACHINE ? Snd.BOSS_ANDROID : Snd.BOSS_REPLICANT;   // Adam, Eve, Simone, Red Girls / Emil, Shadowlords
    }
    @Override public boolean canStartSilent() { return true; }
    @Override public void tick() { volume += ((wanted ? 0.9f : 0f) - volume) * 0.04f; if (!wanted && volume < 0.01f) stop(); }
}
