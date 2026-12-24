package com.nier.automata.core;

import com.mojang.brigadier.StringReader;
import com.mojang.brigadier.exceptions.CommandSyntaxException;
import com.mojang.serialization.Codec;
import com.mojang.serialization.codecs.RecordCodecBuilder;
import com.nier.automata.NierAutomata;
import net.minecraft.core.particles.ParticleOptions;
import net.minecraft.core.particles.ParticleType;
import net.minecraft.network.FriendlyByteBuf;
import net.minecraftforge.registries.DeferredRegister;
import net.minecraftforge.registries.ForgeRegistries;
import net.minecraftforge.registries.RegistryObject;
import org.joml.Vector3f;

/** The mod's own particle: soft light mote, spark streak or smoke, fading from one colour to another. Drop-in for vanilla dust options. */
public record Glow(int style, int from, int to, float size, int life) implements ParticleOptions {
    public static final int MOTE = 0, SPARK = 1, SMOKE = 2;
    public static final DeferredRegister<ParticleType<?>> TYPES = DeferredRegister.create(ForgeRegistries.PARTICLE_TYPES, NierAutomata.MODID);
    private static final Codec<Glow> CODEC = RecordCodecBuilder.create(i -> i.group(
            Codec.INT.fieldOf("style").forGetter(Glow::style), Codec.INT.fieldOf("from").forGetter(Glow::from), Codec.INT.fieldOf("to").forGetter(Glow::to),
            Codec.FLOAT.fieldOf("size").forGetter(Glow::size), Codec.INT.fieldOf("life").forGetter(Glow::life)).apply(i, Glow::new));
    @SuppressWarnings("deprecation")
    private static final Deserializer<Glow> READER = new Deserializer<>() {
        @Override public Glow fromCommand(ParticleType<Glow> t, StringReader r) throws CommandSyntaxException {
            r.expect(' '); int rgb = r.readInt(); r.expect(' '); return new Glow(MOTE, rgb, rgb, r.readFloat(), 14);
        }
        @Override public Glow fromNetwork(ParticleType<Glow> t, FriendlyByteBuf b) { return new Glow(b.readByte(), b.readInt(), b.readInt(), b.readFloat(), b.readVarInt()); }
    };
    public static final RegistryObject<ParticleType<Glow>> TYPE = TYPES.register("glow", () -> new ParticleType<>(true, READER) { @Override public Codec<Glow> codec() { return CODEC; } });

    public Glow(Vector3f c, float size) { this(MOTE, rgb(c), rgb(c), size, 13); }
    public Glow(Vector3f a, Vector3f b, float size) { this(MOTE, rgb(a), rgb(b), size, 13); }
    private static int rgb(Vector3f c) { return (int) (c.x() * 255) << 16 | (int) (c.y() * 255) << 8 | (int) (c.z() * 255); }

    @Override public ParticleType<?> getType() { return TYPE.get(); }
    @Override public void writeToNetwork(FriendlyByteBuf b) { b.writeByte(style); b.writeInt(from); b.writeInt(to); b.writeFloat(size); b.writeVarInt(life); }
    @Override public String writeToString() { return "nierautomata:glow " + from + " " + size; }
}
