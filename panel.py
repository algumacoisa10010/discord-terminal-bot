import asyncio
from rich.console import Console
from rich.table import Table
from rich.panel import Panel

console = Console()


async def start_panel(bot, guild):
    await bot.wait_until_ready()

    while not bot.is_closed():
        try:
            console.clear()

            # ========================
            # PAINEL PRINCIPAL
            # ========================
            console.print(Panel(
                f"[bold cyan]{guild.name}[/bold cyan]\n"
                f"👥 Membros: {guild.member_count}\n"
                f"📁 Canais: {len(guild.channels)}\n"
                f"🏷️ Cargos: {len(guild.roles)}",
                title="DISCORD ADMIN PANEL",
                border_style="blue"
            ))

            # MENU
            console.print("""
[1] Membros
[2] Canais
[3] Cargos
[4] Status
[0] Sair
""")

            choice = console.input(">> ")

            # ========================
            # MEMBROS
            # ========================
            if choice == "1":
                await manage_members(bot, guild)

            elif choice == "2":
                await manage_channels(guild)

            elif choice == "3":
                await manage_roles(guild)

            elif choice == "4":
                show_status(guild)

            elif choice == "0":
                await bot.close()
                break

        except Exception as e:
            console.print(f"[red]Erro geral:[/red] {e}")
            await asyncio.sleep(2)


# ========================
# MEMBROS
# ========================
async def manage_members(bot, guild):
    console.clear()

    table = Table(title="Membros")
    table.add_column("Nome")
    table.add_column("ID")

    for m in guild.members[:20]:
        table.add_row(str(m), str(m.id))

    console.print(table)

    cmd = console.input("kick ID | ban ID | voltar: ")

    try:
        if cmd.startswith("kick"):
            user_id = int(cmd.split()[1])
            member = guild.get_member(user_id)

            if member:
                await member.kick()
                console.print("[red]Kickado[/red]")
                await asyncio.sleep(2)

        elif cmd.startswith("ban"):
            user_id = int(cmd.split()[1])
            user = await bot.fetch_user(user_id)

            await guild.ban(user)
            console.print("[red]Banido[/red]")
            await asyncio.sleep(2)

    except Exception as e:
        console.print(f"[red]Erro:[/red] {e}")
        await asyncio.sleep(2)


# ========================
# CANAIS
# ========================
async def manage_channels(guild):
    console.clear()

    table = Table(title="Canais")
    table.add_column("Nome")
    table.add_column("ID")

    for c in guild.text_channels:
        table.add_row(c.name, str(c.id))

    console.print(table)

    cmd = console.input("create nome | delete id: ")

    try:
        if cmd.startswith("create"):
            name = cmd.split()[1]
            await guild.create_text_channel(name)
            console.print("[green]Criado[/green]")
            await asyncio.sleep(2)

        elif cmd.startswith("delete"):
            cid = int(cmd.split()[1])
            channel = guild.get_channel(cid)

            if channel:
                await channel.delete()
                console.print("[red]Deletado[/red]")
                await asyncio.sleep(2)

    except Exception as e:
        console.print(f"[red]Erro:[/red] {e}")
        await asyncio.sleep(2)


# ========================
# CARGOS
# ========================
async def manage_roles(guild):
    console.clear()

    table = Table(title="Cargos")
    table.add_column("Nome")
    table.add_column("ID")

    for r in guild.roles:
        table.add_row(r.name, str(r.id))

    console.print(table)

    cmd = console.input("create nome | add user_id role_id: ")

    try:
        if cmd.startswith("create"):
            name = cmd.split()[1]
            await guild.create_role(name=name)
            console.print("[green]Criado[/green]")
            await asyncio.sleep(2)

        elif cmd.startswith("add"):
            _, user_id, role_id = cmd.split()

            member = guild.get_member(int(user_id))
            role = guild.get_role(int(role_id))

            if member and role:
                await member.add_roles(role)
                console.print("[green]Adicionado[/green]")
                await asyncio.sleep(2)

    except Exception as e:
        console.print(f"[red]Erro:[/red] {e}")
        await asyncio.sleep(2)


# ========================
# STATUS
# ========================
def show_status(guild):
    console.print(Panel(
        f"Servidor: {guild.name}\n"
        f"Membros: {guild.member_count}\n"
        f"Canais: {len(guild.channels)}\n"
        f"Cargos: {len(guild.roles)}",
        title="STATUS"
    ))

    console.input("Enter para voltar...")
