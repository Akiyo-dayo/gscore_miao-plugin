from gsuid_core.sv import SV
from gsuid_core.bot import Bot
from gsuid_core.models import Event

from ..config import MiaoConfig
from ..auth import can_use_plugin
from ..version import PLUGIN_VERSION
from ..help_data import HELP_GROUPS

sv_help = SV("GsCoreMiao帮助")


@sv_help.on_fullmatch(("喵喵帮助", "喵喵菜单", "miao帮助", "miao菜单"), block=True)
async def send_help(bot: Bot, ev: Event):
    if not MiaoConfig.get_config("EnableHelp").data:
        return
    if not can_use_plugin(ev):
        return await bot.send("当前配置禁止游客使用，仅管理员可调用该指令")

    title = MiaoConfig.get_config("HelpTitle").data
    subtitle = MiaoConfig.get_config("HelpSubTitle").data
    setting_export = MiaoConfig.get_config("EnableSettingExport").data
    setting_reset = MiaoConfig.get_config("EnableSettingReset").data

    lines = [f"{title}", f"{subtitle}", ""]
    idx = 1
    for group in HELP_GROUPS:
        lines.append(f"【{group['group']}】")
        for item in group["items"]:
            cmd = item["cmd"]
            if (not setting_export) and ("设置导出" in cmd):
                continue
            if (not setting_reset) and ("设置重置" in cmd):
                continue
            lines.append(f"{idx}) {cmd} - {item['desc']}")
            idx += 1
        lines.append("")
    msg = "\n".join(lines).strip()
    await bot.send(msg)


@sv_help.on_fullmatch(("喵喵版本", "miao版本"), block=True)
async def send_version(bot: Bot, ev: Event):
    if not MiaoConfig.get_config("EnableVersion").data:
        return
    if not can_use_plugin(ev):
        return await bot.send("当前配置禁止游客使用，仅管理员可调用该指令")
    await bot.send(f"gscore_miao-plugin v{PLUGIN_VERSION}")
