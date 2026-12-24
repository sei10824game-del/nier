package com.nier.automata.unit.machine.client;

import com.nier.automata.client.Meshes;
import com.mojang.blaze3d.vertex.PoseStack;
import com.nier.automata.NierAutomata;
import com.nier.automata.client.NierModel;
import com.nier.automata.client.NierRenderer;
import com.nier.automata.unit.machine.MachineModule;
import com.nier.automata.unit.machine.MachineShot;
import com.nier.automata.unit.machine.MachineUnit;
import com.nier.automata.unit.machine.MachineVariant;
import com.nier.automata.unit.machine.MachineVariant.Arch;
import net.minecraft.client.renderer.entity.EntityRendererProvider;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.util.Mth;
import net.minecraftforge.client.event.EntityRenderersEvent;

/** Client-only registration for every machine module (one renderer per variant, animation class per archetype). */
public final class MachineClient {
    private MachineClient() {}
    private static boolean shotDone;

    public static void renderers(MachineModule m, EntityRenderersEvent.RegisterRenderers e) {
        e.registerEntityRenderer(m.type.get(), ctx -> new Renderer(ctx, m.v));
        if (!shotDone) { shotDone = true; e.registerEntityRenderer(MachineShot.TYPE.get(), com.nier.automata.client.ShotRenderer::new); }
    }

    /** Mesh/texture lookup, most specific first: the unit's own id, then archetype (+ "_m" for medium and large) with the skin suffix. */
    private static String find(MachineVariant v) {
        String base = "machine_" + v.arch().name().toLowerCase(), skin = v.skin().suffix;
        for (String s : new String[]{v.id(), base + (v.small() ? "" : "_m") + skin}) if (Meshes.exists(s)) return s;
        return base + skin;
    }

    private static NierModel<MachineUnit> model(MachineVariant v) {
        var root = Meshes.bake(find(v));
        return switch (v.arch()) {
            case STUBBY -> new StubbyModel(root);
            case BIPED -> new BipedModel(root);
            case FLYER -> new FlyerModel(root);
            case GOLIATH -> new GoliathModel(root);
            case TANK -> new TankModel(root);
            case SPHERE -> new SphereModel(root);
            case MULTILEG -> new MultiLegModel(root);
            case QUAD -> new QuadModel(root);
            case MONSTER -> new MonsterModel(root);
            case EXPLODER -> new ExploderModel(root);
            case SHADE -> new ShadeModel(root);
        };
    }

    /** Scales the shared archetype model to the variant size. */
    static final class Renderer extends NierRenderer<MachineUnit> {
        private final float scale;
        Renderer(EntityRendererProvider.Context ctx, MachineVariant v) {
            super(ctx, 0.4f * v.scale() * (v.arch() == Arch.TANK || v.arch() == Arch.GOLIATH ? 1.6f : 1f), texture(v), model(v));
            scale = v.scale();
        }
        private static java.util.function.Function<MachineUnit, ResourceLocation> texture(MachineVariant v) {
            ResourceLocation t = new ResourceLocation(NierAutomata.MODID, "textures/entity/" + find(v) + ".png");
            return e -> t;
        }
        @Override protected void scale(MachineUnit e, PoseStack ps, float pt) { ps.scale(scale, scale, scale); }
        /** Overheating small machines glow through before they blow up. */
        @Override protected float heat(MachineUnit e, float age) {
            return e.getForm() == 1 && (e.v.arch() == Arch.STUBBY || e.v.arch() == Arch.SPHERE) ? 0.55f + 0.35f * Mth.sin(age * 0.9f) : 0;
        }
    }
}
