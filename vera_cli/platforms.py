"""
Shared platform registry for Vera Agent.

Single source of truth for platform metadata consumed by both
skills_config (label display) and tools_config (default toolset
resolution).  Import ``PLATFORMS`` from here instead of maintaining
duplicate dicts in each module.
"""

from collections import OrderedDict
from typing import NamedTuple


class PlatformInfo(NamedTuple):
    """Metadata for a single platform entry."""
    label: str
    default_toolset: str


# Ordered so that TUI menus are deterministic.
PLATFORMS: OrderedDict[str, PlatformInfo] = OrderedDict([
    ("cli",            PlatformInfo(label="🖥️  CLI",            default_toolset="vera-cli")),
    ("telegram",       PlatformInfo(label="📱 Telegram",        default_toolset="vera-telegram")),
    ("discord",        PlatformInfo(label="💬 Discord",         default_toolset="vera-discord")),
    ("slack",          PlatformInfo(label="💼 Slack",           default_toolset="vera-slack")),
    ("whatsapp",       PlatformInfo(label="📱 WhatsApp",        default_toolset="vera-whatsapp")),
    ("signal",         PlatformInfo(label="📡 Signal",          default_toolset="vera-signal")),
    ("bluebubbles",    PlatformInfo(label="💙 BlueBubbles",     default_toolset="vera-bluebubbles")),
    ("email",          PlatformInfo(label="📧 Email",           default_toolset="vera-email")),
    ("homeassistant",  PlatformInfo(label="🏠 Home Assistant",  default_toolset="vera-homeassistant")),
    ("mattermost",     PlatformInfo(label="💬 Mattermost",      default_toolset="vera-mattermost")),
    ("matrix",         PlatformInfo(label="💬 Matrix",          default_toolset="vera-matrix")),
    ("dingtalk",       PlatformInfo(label="💬 DingTalk",        default_toolset="vera-dingtalk")),
    ("feishu",         PlatformInfo(label="🪽 Feishu",          default_toolset="vera-feishu")),
    ("wecom",          PlatformInfo(label="💬 WeCom",           default_toolset="vera-wecom")),
    ("wecom_callback", PlatformInfo(label="💬 WeCom Callback",  default_toolset="vera-wecom-callback")),
    ("weixin",         PlatformInfo(label="💬 Weixin",          default_toolset="vera-weixin")),
    ("qqbot",          PlatformInfo(label="💬 QQBot",           default_toolset="vera-qqbot")),
    ("webhook",        PlatformInfo(label="🔗 Webhook",         default_toolset="vera-webhook")),
    ("api_server",     PlatformInfo(label="🌐 API Server",      default_toolset="vera-api-server")),
    ("cron",           PlatformInfo(label="⏰ Cron",            default_toolset="vera-cron")),
])


def platform_label(key: str, default: str = "") -> str:
    """Return the display label for a platform key, or *default*."""
    info = PLATFORMS.get(key)
    return info.label if info is not None else default
