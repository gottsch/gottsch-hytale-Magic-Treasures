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
package mod.gottsch.hytale.magictreasures.core.spell;

import com.hypixel.hytale.component.CommandBuffer;
import com.hypixel.hytale.component.Ref;
import com.hypixel.hytale.component.Store;
import com.hypixel.hytale.component.query.Query;
import com.hypixel.hytale.server.core.asset.type.attitude.Attitude;
import com.hypixel.hytale.server.core.inventory.ItemStack;
import com.hypixel.hytale.server.core.modules.entity.damage.Damage;
import com.hypixel.hytale.server.core.modules.entity.damage.DeathComponent;
import com.hypixel.hytale.server.core.modules.entity.damage.DeathSystems;
import com.hypixel.hytale.server.core.universe.PlayerRef;
import com.hypixel.hytale.server.core.universe.world.storage.EntityStore;
import com.hypixel.hytale.server.npc.role.support.WorldSupport;
import mod.gottsch.hytale.magictreasures.core.jewelry.Jewelry;
import mod.gottsch.hytale.magictreasures.core.jewelry.JewelryState;
import mod.gottsch.hytale.magictreasures.core.jewelry.JewelryStats;
import mod.gottsch.hytale.magictreasures.core.wear.WornJewelry;

import javax.annotation.Nonnull;

/**
 * Feeds the worn pieces that refill from kills (a definition's {@code SoulCharge}, the Caged
 * Soul ring, v1.3): when a hostile mob dies to a player's hit, each such piece the player
 * wears gains its {@code SoulCharge}, up to its maximum. The kill is the death's own damage:
 * a direct hit, an arrow (its shooter), or this mod's spell hits, which give the wearer the
 * kill. Those pieces never refill with time ({@link Refill#catchUp}).
 *
 * @author Mark Gottschling on 11/19/2026
 */
public class SoulCageSystem extends DeathSystems.OnDeathSystem {

    @Nonnull
    @Override
    public Query<EntityStore> getQuery() {
        return WorldSupport.getComponentType();
    }

    @Override
    public void onComponentAdded(@Nonnull Ref<EntityStore> ref, @Nonnull DeathComponent death,
                                 @Nonnull Store<EntityStore> store, @Nonnull CommandBuffer<EntityStore> commandBuffer) {
        WorldSupport support = store.getComponent(ref, WorldSupport.getComponentType());
        Damage damage = death.getDeathInfo();
        if (support == null || support.getDefaultPlayerAttitude() != Attitude.HOSTILE || damage == null
                || !(damage.getSource() instanceof Damage.EntitySource source)) {
            return;
        }
        Ref<EntityStore> killer = source.getRef();
        if (killer == null || !killer.isValid() || killer.getStore() != store
                || store.getComponent(killer, PlayerRef.getComponentType()) == null) {
            return;
        }
        WornJewelry worn = WornJewelry.of(killer, store);
        for (int i = 0; i < worn.pieces().size(); i++) {
            ItemStack piece = worn.pieces().get(i);
            JewelryStats stats = Jewelry.stats(piece);
            JewelryState state = Jewelry.state(piece);
            if (!stats.known() || state == null || stats.definition().getSoulCharge() <= 0
                    || state.getMana() >= stats.maxMana()) {
                continue;
            }
            double mana = Math.min(stats.maxMana(), state.getMana() + stats.definition().getSoulCharge());
            worn.replace(worn.pieceSlots().get(i), Jewelry.withState(piece, state.copy().setMana(mana)));
        }
    }
}
