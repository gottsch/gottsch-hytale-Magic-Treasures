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
package mod.gottsch.hytale.magictreasures.core.command;

import com.hypixel.hytale.component.Ref;
import com.hypixel.hytale.component.Store;
import com.hypixel.hytale.server.core.asset.type.item.config.ItemStackContainerConfig;
import com.hypixel.hytale.server.core.command.system.CommandContext;
import com.hypixel.hytale.server.core.command.system.basecommands.AbstractPlayerCommand;
import com.hypixel.hytale.server.core.entity.entities.Player;
import com.hypixel.hytale.server.core.inventory.ItemStack;
import com.hypixel.hytale.server.core.inventory.container.ItemContainer;
import com.hypixel.hytale.server.core.inventory.container.ItemStackItemContainer;
import com.hypixel.hytale.server.core.universe.PlayerRef;
import com.hypixel.hytale.server.core.universe.world.World;
import com.hypixel.hytale.server.core.universe.world.storage.EntityStore;
import mod.gottsch.hytale.magictreasures.core.lang.Lang;
import mod.gottsch.hytale.magictreasures.core.wear.JewelryCasePage;
import mod.gottsch.hytale.magictreasures.core.wear.WornJewelry;

import javax.annotation.Nonnull;

/**
 * /mt case: opens the Treasures Case page for the case in the player's inventory, wherever
 * it is. Right-clicking the held case doesn't open it while a shield is in the off hand: the
 * shield's guard takes the right-click (Mark, Nov 19). Open to every player.
 *
 * @author Mark Gottschling on 11/19/2026
 */
public class CaseCommand extends AbstractPlayerCommand {

    public CaseCommand() {
        super("case", "server.magictreasures.commands.case.desc");
        this.setPermissionGroups(MagicTreasuresCommand.PERMISSION_EVERYONE);
    }

    @Override
    protected void execute(@Nonnull CommandContext context, @Nonnull Store<EntityStore> store,
                           @Nonnull Ref<EntityStore> ref, @Nonnull PlayerRef playerRef, @Nonnull World world) {
        Player player = store.getComponent(ref, Player.getComponentType());
        WornJewelry worn = WornJewelry.of(ref, store);
        ItemContainer section = worn.section();
        if (player == null || section == null || worn.caseLocation() == null) {
            context.sendMessage(Lang.of("case.none"));
            return;
        }
        short slot = worn.caseSlot();
        ItemStack held = section.getItemStack(slot);
        if (ItemStack.isEmpty(held) || !WornJewelry.CASE_ITEM_ID.equals(held.getItemId())) {
            context.sendMessage(Lang.of("case.none"));
            return;
        }
        ItemStackContainerConfig config = held.getItem().getItemStackContainerConfig();
        if (config != null && ItemStackItemContainer.ensureConfiguredContainer(section, slot, config) == null) {
            context.sendMessage(Lang.of("case.none"));
            return;
        }
        JewelryCasePage page = new JewelryCasePage(playerRef, section, slot);
        page.tidy();
        player.getPageManager().openCustomPage(ref, store, page);
    }
}
