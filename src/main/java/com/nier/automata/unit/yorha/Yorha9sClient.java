package com.nier.automata.unit.yorha;

import com.nier.automata.client.Meshes;
import com.nier.automata.client.NierRenderer;
import net.minecraft.resources.ResourceLocation;
import net.minecraftforge.client.event.EntityRenderersEvent;

public final class Yorha9sClient {
    static final ResourceLocation T0 = Yorha2bClient.tex("yorha_9s");

    static void renderers(EntityRenderersEvent.RegisterRenderers e, Yorha9sModule m) {
        e.registerEntityRenderer(m.type.get(), ctx -> new NierRenderer<>(ctx, 0.5f, u -> T0, new Yorha9sModel(Meshes.bake("yorha_9s"))));
    }
}
