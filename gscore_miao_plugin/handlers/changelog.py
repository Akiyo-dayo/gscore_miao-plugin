from gsuid_core.sv import SV
from gsuid_core.bot import Bot
from gsuid_core.models import Event

from ..config import MiaoConfig
from ..auth import can_use_plugin
from ..version import CHANGELOGS

sv_changelog = SV("GsCoreMiao更新日志")


@sv_changelog.on_fullmatch(("喵喵更新日志", "miao更新日志", "喵喵changelog"), block=True)
async def send_changelog(bot: Bot, ev: Event):
    if not can_use_plugin(ev):
        return await bot.send("当前配置禁止游客使用，仅管理员可调用该指令")

    limit = MiaoConfig.get_config("UpdateLogLimit").data
    logs = CHANGELOGS[:limit]

    lines = ["【gscore_miao-plugin 更新日志】"]
    for item in logs:
        lines.append(f"\n{item['version']} ({item['date']})")
        for x in item.get("items", []):
            lines.append(f"- {x}")

    await bot.send("\n".join(lines))
