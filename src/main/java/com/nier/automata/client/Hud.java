package com.nier.automata.client;

import com.mojang.blaze3d.vertex.PoseStack;
import com.mojang.blaze3d.vertex.VertexConsumer;
import com.nier.automata.NierAutomata;
import com.nier.automata.core.Faction;
import com.nier.automata.core.NierUnit;
import java.util.ArrayList;
import java.util.List;
import java.util.WeakHashMap;
import java.util.UUID;
import java.util.HashMap;
import net.minecraft.client.Minecraft;
import net.minecraft.client.gui.Font;
import net.minecraft.client.gui.GuiGraphics;
import net.minecraft.client.renderer.MultiBufferSource;
import net.minecraft.client.renderer.RenderType;
import net.minecraft.network.chat.Component;
import net.minecraft.network.chat.contents.TranslatableContents;
import net.minecraft.util.Mth;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.phys.Vec3;
import net.minecraftforge.client.event.CustomizeGuiOverlayEvent;
import net.minecraftforge.client.event.RenderLevelStageEvent;
import net.minecraftforge.event.TickEvent;

/** Automata-style read-outs: beige boss gauge, a thin gauge over units that were just hit, and flying damage numbers. */
public final class Hud {
    private Hud() {}
    private static final int INK = 0x454138, PAPER = 0xDAD4BB, LOSS = 0xCD664D;
    private static final double RANGE = 48 * 48;
    /** Per-unit gauge: last seen health, the slowly draining "loss" part (0..1) and when it was last hit. */
    private static final class Gauge { float hp = -1, lag = 1; int hit = -999; }
    private static final class Pop { Vec3 at; String text; int rgb, age; float scale, dx; }
    private static final WeakHashMap<NierUnit, Gauge> GAUGES = new WeakHashMap<>();
    private static final HashMap<UUID, Float> BOSS_LAG = new HashMap<>();
    private static final List<Pop> POPS = new ArrayList<>();
    private static int clock, titleAt = -999;
    private static final java.util.Set<java.util.UUID> TITLED = new java.util.HashSet<>();      // each encounter is announced once
    private static Component title = Component.empty();

    public static void onTick(TickEvent.ClientTickEvent e) {
        Minecraft mc = Minecraft.getInstance();
        if (e.phase != TickEvent.Phase.END || mc.isPaused()) return;
        if (mc.level == null || mc.player == null) { POPS.clear(); GAUGES.clear(); BOSS_LAG.clear(); BossMusic.tick(null); return; }
        clock++;
        POPS.removeIf(p -> ++p.age > 24);
        NierUnit boss = null; double best = 64 * 64;
        for (Entity x : mc.level.entitiesForRendering()) if (x instanceof NierUnit u) {
            double d = u.distanceToSqr(mc.player);
            if (d < best && u.isBoss() && u.isAlive() && u.isAggressive()) { best = d; boss = u; }
            if (d > RANGE) continue;
            Gauge g = GAUGES.computeIfAbsent(u, k -> new Gauge());
            float hp = u.getHealth(), loss = g.hp - hp;
            if (g.hp >= 0 && loss >= 0.5f) {
                g.hit = clock; Pop p = new Pop(); float w = u.getBbWidth();
                p.at = u.position().add((u.getRandom().nextFloat() - 0.5) * w, u.getBbHeight() * (0.55 + u.getRandom().nextFloat() * 0.35), (u.getRandom().nextFloat() - 0.5) * w);
                p.text = Integer.toString(Math.round(loss * 10)); p.rgb = u.faction() == Faction.MACHINE ? 0xFFFFFF : 0xFF8A70;
                p.scale = 1 + Math.min(1.4f, loss / u.getMaxHealth() * 5); p.dx = (u.getRandom().nextFloat() - 0.5f) * 0.05f; POPS.add(p);
            }
            g.hp = hp; float f = hp / u.getMaxHealth(); g.lag = g.lag < f ? f : clock - g.hit > 8 ? Math.max(f, g.lag - 0.03f) : g.lag;
        }
        BossMusic.tick(boss);
        if (boss != null && TITLED.add(boss.getUUID())) { titleAt = clock; title = boss.getType().getDescription(); }
    }

    // ---- in the world ----
    public static void onRender(RenderLevelStageEvent e) {
        if (e.getStage() != RenderLevelStageEvent.Stage.AFTER_PARTICLES || Minecraft.getInstance().options.hideGui && System.getProperty("nier.preview") == null) return;
        Minecraft mc = Minecraft.getInstance(); Vec3 cam = e.getCamera().getPosition(); PoseStack ps = e.getPoseStack(); float pt = e.getPartialTick();
        MultiBufferSource.BufferSource buf = mc.renderBuffers().bufferSource();
        for (var en : GAUGES.entrySet()) {
            NierUnit u = en.getKey(); Gauge g = en.getValue(); int since = clock - g.hit;
            if (since > 80 || u.isRemoved() || u.isInvisible() || u.isBoss()) continue;
            float a = Math.min(1, (80 - since) / 12f) * (u.isAlive() ? 1 : Math.max(0, 1 - u.deathTime / 10f)), w = Mth.clamp(u.getBbWidth() * 0.7f, 0.45f, 1.6f), h = 0.045f;
            ps.pushPose(); ps.translate(Mth.lerp(pt, u.xOld, u.getX()) - cam.x, Mth.lerp(pt, u.yOld, u.getY()) + u.getBbHeight() + 0.35 - cam.y, Mth.lerp(pt, u.zOld, u.getZ()) - cam.z);
            ps.mulPose(e.getCamera().rotation()); ps.scale(-1, 1, 1);
            VertexConsumer vc = buf.getBuffer(RenderType.textBackground()); float f = Math.max(0, u.getHealth() / u.getMaxHealth());
            quad(vc, ps, -w - 0.02f, w + 0.02f, -h - 0.02f, h + 0.02f, 0, INK, a * 0.75f);
            quad(vc, ps, -w, -w + 2 * w * g.lag, -h, h, 0.001f, LOSS, a); quad(vc, ps, -w, -w + 2 * w * f, -h, h, 0.002f, PAPER, a);
            ps.popPose();
        }
        Font font = mc.font;
        for (Pop p : POPS) {
            float t = p.age + pt, a = Mth.clamp((24 - t) / 8f, 0.02f, 1), s = 0.028f * p.scale * (t < 4 ? 1.9f - 0.225f * t : 1);
            ps.pushPose(); ps.translate(p.at.x - cam.x, p.at.y - cam.y, p.at.z - cam.z); ps.mulPose(e.getCamera().rotation());
            ps.translate(p.dx * t, 0.5 * (1 - Math.exp(-t * 0.18)), 0); ps.scale(-s, -s, s);
            int c = (int) (a * 255) << 24, w = font.width(p.text);
            for (int[] o : new int[][]{{1, 0}, {-1, 0}, {0, 1}, {0, -1}}) font.drawInBatch(p.text, -w / 2f + o[0] * 0.7f, o[1] * 0.7f, c | INK, false, ps.last().pose(), buf, Font.DisplayMode.NORMAL, 0, 0xF000F0);
            ps.translate(0, 0, -0.05); font.drawInBatch(p.text, -w / 2f, 0, c | p.rgb, false, ps.last().pose(), buf, Font.DisplayMode.NORMAL, 0, 0xF000F0);
            ps.popPose();
        }
        buf.endBatch();
    }
    private static void quad(VertexConsumer vc, PoseStack ps, float x0, float x1, float y0, float y1, float z, int rgb, float a) {
        var m = ps.last().pose(); int r = rgb >> 16 & 255, g = rgb >> 8 & 255, b = rgb & 255, al = (int) (a * 255);
        vc.vertex(m, x0, y0, z).color(r, g, b, al).uv2(0xF000F0).endVertex(); vc.vertex(m, x1, y0, z).color(r, g, b, al).uv2(0xF000F0).endVertex();
        vc.vertex(m, x1, y1, z).color(r, g, b, al).uv2(0xF000F0).endVertex(); vc.vertex(m, x0, y1, z).color(r, g, b, al).uv2(0xF000F0).endVertex();
    }

    // ---- encounter title: ruled lines sweep open, the name fades through ----
    public static void onOverlay(net.minecraftforge.client.event.RenderGuiEvent.Post e) {
        float t = clock - titleAt + e.getPartialTick(); if (t > 90) return;
        GuiGraphics g = e.getGuiGraphics(); Font font = Minecraft.getInstance().font; int W = e.getWindow().getGuiScaledWidth(), y = e.getWindow().getGuiScaledHeight() * 2 / 5;
        float in = 1 - (float) Math.pow(1 - Mth.clamp(t / 14f, 0, 1), 3), a = Mth.clamp((90 - t) / 18f, 0, 1); int al = (int) (a * 255); if (al < 8) return;
        float s = Math.min(3f, (W - 60f) / Math.max(1, font.width(title))); int half = Math.round((font.width(title) * s / 2 + 26) * in), h = Math.round(4.5f * s);
        g.fillGradient(W / 2 - half, y - h - 10, W / 2 + half, y + h + 9, (int) (a * 150) << 24 | INK, (int) (a * 90) << 24 | INK);
        for (int d : new int[]{-h - 10, h + 8}) { g.fill(W / 2 - half, y + d, W / 2 + half, y + d + 1, al << 24 | PAPER); g.fill(W / 2 - half - 3, y + d - 1, W / 2 - half, y + d + 2, al << 24 | PAPER); g.fill(W / 2 + half, y + d - 1, W / 2 + half + 3, y + d + 2, al << 24 | PAPER); }
        int ta = (int) (a * 255 * Mth.clamp((t - 5) / 10f, 0, 1)); if (ta < 8) return;
        g.pose().pushPose(); g.pose().translate(W / 2f, y, 0); g.pose().scale(s, s, 1); g.drawString(font, title, -font.width(title) / 2, -4, ta << 24 | PAPER, false); g.pose().popPose();
    }

    // ---- boss gauge ----
    public static void onBossBar(CustomizeGuiOverlayEvent.BossEventProgress e) {
        Component name = e.getBossEvent().getName();
        if (!(name.getContents() instanceof TranslatableContents tc) || !tc.getKey().contains("." + NierAutomata.MODID + ".")) return;
        e.setCanceled(true); e.setIncrement(26);
        GuiGraphics g = e.getGuiGraphics(); Font font = Minecraft.getInstance().font;
        int w = Math.min(260, e.getWindow().getGuiScaledWidth() - 40), x = (e.getWindow().getGuiScaledWidth() - w) / 2, y = e.getY() - 6;
        float f = e.getBossEvent().getProgress(), lag = Math.max(f, BOSS_LAG.getOrDefault(e.getBossEvent().getId(), f)); lag = Math.max(f, lag - Math.max(0.0008f, (lag - f) * 0.02f));
        BOSS_LAG.put(e.getBossEvent().getId(), lag);
        g.fill(x - 6, y - 2, x + w + 6, y + 21, 0x66000000 | INK);
        g.fill(x, y + 2, x + 5, y + 7, 0xFF000000 | PAPER); g.drawString(font, name, x + 9, y, 0xFF000000 | PAPER, false);
        String pc = Mth.ceil(f * 100) + "%"; g.drawString(font, pc, x + w - font.width(pc), y, 0xFF000000 | PAPER, false);
        g.fill(x, y + 10, x + w, y + 11, 0x90000000 | PAPER); g.fill(x, y + 18, x + w, y + 19, 0x90000000 | PAPER);
        g.fill(x, y + 12, x + w, y + 17, 0xA0000000 | 0x2A2822);
        g.fill(x, y + 12, x + Math.round(w * lag), y + 17, 0xFF000000 | LOSS); g.fill(x, y + 12, x + Math.round(w * f), y + 17, 0xFF000000 | PAPER);
        for (int i = 1; i < 10; i++) g.fill(x + w * i / 10, y + 12, x + w * i / 10 + 1, y + 17, 0x60000000 | INK);
        g.fill(x - 4, y + 10, x - 2, y + 19, 0xFF000000 | PAPER); g.fill(x + w + 2, y + 10, x + w + 4, y + 19, 0xFF000000 | PAPER);
    }
}
