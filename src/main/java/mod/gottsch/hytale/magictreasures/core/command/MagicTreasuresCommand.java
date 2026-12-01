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

import com.hypixel.hytale.server.core.command.system.basecommands.AbstractCommandCollection;

/**
 * Root /magictreasures (alias /mt) command that holds the plugin's subcommands.
 * The test subcommands need the generated permission node (operators).
 *
 * @author Mark Gottschling on 11/08/2026
 */
public class MagicTreasuresCommand extends AbstractCommandCollection {
    /**
     * The permission group every player is in, for the subcommands open to everyone (what the
     * deprecated {@code setPermissionGroup(GameMode.Adventure)} sets).
     */
    public static final String PERMISSION_EVERYONE = "hytale:Adventurer";

    public MagicTreasuresCommand() {
        super("magictreasures", "server.magictreasures.commands.magictreasures.desc");
        this.addAliases("mt");
        // open, so players reach worn and cutting; other subcommands keep their own node
        this.setPermissionGroups(PERMISSION_EVERYONE);
        this.addSubCommand(new GiveCommand());
        this.addSubCommand(new InfoCommand());
        this.addSubCommand(new WornCommand());
        this.addSubCommand(new CaseCommand());
        this.addSubCommand(new HitsCommand());
        this.addSubCommand(new CuttingCommand());
        this.addSubCommand(new SetCuttingCommand());
        this.addSubCommand(new LootCommand());
    }
}
