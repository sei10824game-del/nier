package com.nier.automata;

import com.nier.automata.core.UnitModule;
import net.minecraftforge.client.event.EntityRenderersEvent;
import net.minecraftforge.eventbus.api.IEventBus;

public final class ClientSetup {
    static void init(IEventBus bus) {
        if (System.getProperty("nier.preview") != null) net.minecraftforge.common.MinecraftForge.EVENT_BUS.addListener(com.nier.automata.client.PreviewDriver::onTick);
        var forge = net.minecraftforge.common.MinecraftForge.EVENT_BUS;
        forge.addListener(com.nier.automata.client.Vfx::onRender); forge.addListener(com.nier.automata.client.Vfx::onCamera); forge.addListener(com.nier.automata.client.Vfx::onTick);
        forge.addListener(com.nier.automata.client.Hud::onTick); forge.addListener(com.nier.automata.client.Hud::onRender); forge.addListener(com.nier.automata.client.Hud::onBossBar); forge.addListener(com.nier.automata.client.Hud::onOverlay);
        bus.addListener((net.minecraftforge.client.event.RegisterShadersEvent e) -> { try { com.nier.automata.client.GlowParticle.shaders(e); } catch (java.io.IOException x) { throw new java.io.UncheckedIOException(x); } });
        bus.addListener((net.minecraftforge.client.event.RegisterParticleProvidersEvent e) -> e.registerSpriteSet(com.nier.automata.core.Glow.TYPE.get(), com.nier.automata.client.GlowParticle.Provider::new));
        bus.addListener((EntityRenderersEvent.RegisterRenderers e) -> { for (UnitModule<?> m : Modules.ALL) m.registerRenderers(e); });
    }
}
