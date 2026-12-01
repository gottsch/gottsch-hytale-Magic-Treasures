/*
 * This file is part of  Magic Treasures.
 * Copyright (c) 2026 Mark Gottschling (gottsch)
 *
 * Magic Treasures is free software: you can redistribute it and/or modify
 * it under the terms of the GNU Lesser General Public License as published by
 * the Free Software Foundation, either version 3 of the License, or
 * (at your option) any later version.
 *
 * Magic Treasures is distributed in the hope that it will be useful,
 * but WITHOUT ANY WARRANTY; without even the implied warranty of
 * MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
 * GNU Lesser General Public License for more details.
 *
 * You should have received a copy of the GNU Lesser General Public License
 * along with Magic Treasures.  If not, see <http://www.gnu.org/licenses/lgpl>.
 */
package mod.gottsch.hytale.magictreasures.core.hud;

import com.hypixel.hytale.codec.Codec;
import com.hypixel.hytale.codec.KeyedCodec;
import com.hypixel.hytale.codec.builder.BuilderCodec;
import com.hypixel.hytale.component.Component;
import com.hypixel.hytale.component.ComponentAccessor;
import com.hypixel.hytale.component.ComponentType;
import com.hypixel.hytale.component.Ref;
import com.hypixel.hytale.server.core.universe.world.storage.EntityStore;

/**
 * A player's Magic Treasures settings, saved with the player (registered with an id and codec,
 * as {@code GemCuttingSkill} is) and switched from the Treasures Case page:
 * <ul>
 *     <li>whether spell cooldowns show on the HUD as seconds (the default) or as bars;</li>
 *     <li>when the worn-jewelry HUD shows: always (the default), only the pieces whose
     *     spells are cooling down or whose charge is refilling, or never (v1.3, Nov 19);</li>
 *     <li>whether worn jewelry is drawn on the player (the default) or hidden; the pieces
 *     still work (v1.3, Nov 19).</li>
 * </ul>
 * Instances are not changed once stored: {@link #copy()} one, change it and store it.
 *
 * @author Mark Gottschling on 11/19/2026
 */
public class HudSettings implements Component<EntityStore> {
    /** The id it is saved under. */
    public static final String ID = "MagicTreasures_HudSettings";

    public static final BuilderCodec<HudSettings> CODEC = BuilderCodec.builder(HudSettings.class,
                    HudSettings::new)
            .append(new KeyedCodec<>("CooldownBars", Codec.BOOLEAN),
                    (s, v) -> s.cooldownBars = v, s -> s.cooldownBars).add()
            .append(new KeyedCodec<>("HudShow", Codec.STRING),
                    (s, v) -> s.hudShow = HudShow.byName(v), s -> s.hudShow.name()).add()
            .append(new KeyedCodec<>("HideWorn", Codec.BOOLEAN),
                    (s, v) -> s.hideWorn = v, s -> s.hideWorn).add()
            .build();

    private static final HudSettings DEFAULTS = new HudSettings();

    private static ComponentType<EntityStore, HudSettings> componentType;

    private boolean cooldownBars;
    private HudShow hudShow = HudShow.ALWAYS;
    private boolean hideWorn;

    public HudSettings() {
    }

    public static ComponentType<EntityStore, HudSettings> getComponentType() {
        return componentType;
    }

    /** Set once, when the plugin registers the component. */
    public static void setComponentType(ComponentType<EntityStore, HudSettings> type) {
        componentType = type;
    }

    /**
     * @return the player's settings, or the defaults if they never changed any
     */
    public static HudSettings of(Ref<EntityStore> ref, ComponentAccessor<EntityStore> accessor) {
        HudSettings settings = componentType == null ? null : accessor.getComponent(ref, componentType);
        return settings == null ? DEFAULTS : settings;
    }

    /**
     * @return true if the player shows cooldowns as bars, false (the default) for seconds
     */
    public static boolean cooldownBars(Ref<EntityStore> ref, ComponentAccessor<EntityStore> accessor) {
        return of(ref, accessor).cooldownBars;
    }

    public boolean isCooldownBars() {
        return cooldownBars;
    }

    public HudSettings setCooldownBars(boolean cooldownBars) {
        this.cooldownBars = cooldownBars;
        return this;
    }

    public HudShow getHudShow() {
        return hudShow;
    }

    public HudSettings setHudShow(HudShow hudShow) {
        this.hudShow = hudShow == null ? HudShow.ALWAYS : hudShow;
        return this;
    }

    public boolean isHideWorn() {
        return hideWorn;
    }

    public HudSettings setHideWorn(boolean hideWorn) {
        this.hideWorn = hideWorn;
        return this;
    }

    public HudSettings copy() {
        return new HudSettings().setCooldownBars(cooldownBars).setHudShow(hudShow).setHideWorn(hideWorn);
    }

    @Override
    public HudSettings clone() {
        return copy();
    }

    /**
     * When the worn-jewelry HUD shows.
     *
     * @author Mark Gottschling on 11/19/2026
     */
    public enum HudShow {
        /** Whenever jewelry is worn (the default). */
        ALWAYS,
        /**
         * Only the pieces changing: a spell cooling down or the charge refilling (Mark,
         * Nov 20; was the whole HUD while any spell cooled down).
         */
        CHANGES,
        /** Never. */
        OFF;

        /**
         * @return the next one, for the case page's button
         */
        public HudShow next() {
            return values()[(ordinal() + 1) % values().length];
        }

        public static HudShow byName(String name) {
            if ("COOLDOWN".equalsIgnoreCase(name)) {
                // its name for a day (Nov 19)
                return CHANGES;
            }
            for (HudShow show : values()) {
                if (show.name().equalsIgnoreCase(name)) {
                    return show;
                }
            }
            return ALWAYS;
        }
    }
}
