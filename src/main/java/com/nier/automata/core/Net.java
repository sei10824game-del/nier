package com.nier.automata.core;

import com.nier.automata.NierAutomata;
import net.minecraft.network.FriendlyByteBuf;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.world.phys.Vec3;
import net.minecraftforge.api.distmarker.Dist;
import net.minecraftforge.fml.DistExecutor;
import net.minecraftforge.network.NetworkRegistry;
import net.minecraftforge.network.PacketDistributor;
import net.minecraftforge.network.simple.SimpleChannel;

/** One server->client message: "play visual effect". */
public final class Net {
    private Net() {}
    private static final String V = "1";
    private static final SimpleChannel CH = NetworkRegistry.newSimpleChannel(new ResourceLocation(NierAutomata.MODID, "fx"), () -> V, V::equals, V::equals);

    /** type = Fx.V_*; f = effect parameters (positions relative to x,y,z are absolute doubles packed as floats around the origin). */
    public record Effect(int type, int rgb, double x, double y, double z, float[] f) {
        void write(FriendlyByteBuf b) { b.writeByte(type); b.writeInt(rgb); b.writeDouble(x); b.writeDouble(y); b.writeDouble(z); b.writeByte(f.length); for (float v : f) b.writeFloat(v); }
        static Effect read(FriendlyByteBuf b) {
            int t = b.readByte(), c = b.readInt(); double x = b.readDouble(), y = b.readDouble(), z = b.readDouble(); float[] f = new float[b.readUnsignedByte()];
            for (int i = 0; i < f.length; i++) f[i] = b.readFloat(); return new Effect(t, c, x, y, z, f);
        }
    }

    public static void init() {
        CH.registerMessage(0, Effect.class, Effect::write, Effect::read, (m, ctx) -> {
            ctx.get().enqueueWork(() -> DistExecutor.unsafeRunWhenOn(Dist.CLIENT, () -> () -> com.nier.automata.client.Vfx.add(m)));
            ctx.get().setPacketHandled(true);
        });
    }
    static void play(ServerLevel l, int type, int rgb, Vec3 at, float... f) {
        CH.send(PacketDistributor.NEAR.with(() -> new PacketDistributor.TargetPoint(at.x, at.y, at.z, 80, l.dimension())), new Effect(type, rgb, at.x, at.y, at.z, f));
    }
}
