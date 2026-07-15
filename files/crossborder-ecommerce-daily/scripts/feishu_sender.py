"""
飞书 Open API 消息发送器
使用 App ID + App Secret 通过飞书 Open API 发送消息。

用法:
  python feishu_sender.py test              # 发送测试消息，列出可用群
  python feishu_sender.py test oc_xxx       # 发送测试到指定群 chat_id
  python feishu_sender.py report            # 发送今日日报到第一个可用群
  python feishu_sender.py report oc_xxx     # 发送今日日报到指定群

依赖:
  pip install requests python-dotenv

环境变量 (.env):
  FEISHU_APP_ID       # 飞书自建应用 App ID
  FEISHU_APP_SECRET   # 飞书自建应用 App Secret
  FEISHU_CHAT_ID      # (可选) 目标群 ID, 不填则自动检测

飞书后台配置:
  1. 创建自建应用: https://open.feishu.cn/app
  2. 添加机器人能力
  3. 安全设置 → IP 白名单 → 0.0.0.0/0 (开发测试)
  4. 版本管理与发布 → 创建版本 → 提交发布
  5. 拉机器人进目标群: 群设置 → 群机器人 → 添加机器人
"""

import json
import os
import sys
from pathlib import Path

import requests
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parent.parent
load_dotenv(ROOT / ".env")

APP_ID = os.getenv("FEISHU_APP_ID") or ""
APP_SECRET = os.getenv("FEISHU_APP_SECRET") or ""
CHAT_ID = os.getenv("FEISHU_CHAT_ID") or ""


def get_tenant_token(app_id: str, app_secret: str) -> str:
    """获取飞书 tenant_access_token"""
    resp = requests.post(
        "https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal",
        json={"app_id": app_id, "app_secret": app_secret},
        timeout=15,
    )
    data = resp.json()
    if data.get("code") != 0:
        raise RuntimeError(f"获取 token 失败: {data}")
    return data["tenant_access_token"]


def send_text_message(token: str, text: str, chat_id: str = "") -> dict:
    """发送文本消息。chat_id 为空时自动搜索第一个可用群。"""
    if not chat_id:
        groups = list_groups(token)
        if not groups:
            raise RuntimeError(
                "没有找到可发送的群。请先将机器人拉入目标群："
                "飞书 → 群设置 → 群机器人 → 添加机器人"
            )
        chat_id = groups[0]["chat_id"]
        print(f"自动选择群: {groups[0]['name']} ({chat_id})")

    resp = requests.post(
        "https://open.feishu.cn/open-apis/im/v1/messages?receive_id_type=chat_id",
        headers={"Authorization": f"Bearer {token}"},
        json={
            "receive_id": chat_id,
            "msg_type": "text",
            "content": json.dumps({"text": text}),
        },
        timeout=20,
    )
    data = resp.json()
    if data.get("code") != 0:
        # 常见错误码:
        # 10003 -> bot not in group -> 需要手动拉入
        # 99991663 -> group not found -> chat_id 无效
        raise RuntimeError(
            f"发送消息失败 (code={data.get('code')}): {data.get('msg', '')}"
        )
    return data


def list_groups(token: str) -> list:
    """获取机器人所在的群列表"""
    resp = requests.get(
        "https://open.feishu.cn/open-apis/im/v1/chats",
        headers={"Authorization": f"Bearer {token}"},
        params={"page_size": 20},
        timeout=15,
    )
    data = resp.json()
    if data.get("code") != 0:
        raise RuntimeError(f"获取群列表失败: {data}")
    items = data.get("data", {}).get("items", [])
    return [{"chat_id": i["chat_id"], "name": i.get("name", "")} for i in items]


def main():
    if not APP_ID or not APP_SECRET:
        print("错误: FEISHU_APP_ID 和 FEISHU_APP_SECRET 未配置")
        print("请在 .env 中添加以下内容：")
        print("  FEISHU_APP_ID=cli_xxxxxxxxxxxxxx")
        print("  FEISHU_APP_SECRET=xxxxxxxxxxxxxxxxxxxxxxxx")
        sys.exit(1)

    print("🔄 获取飞书 tenant_access_token...")
    token = get_tenant_token(APP_ID, APP_SECRET)
    print("✅ Token 获取成功")

    # 优先使用命令行参数指定的 chat_id，其次环境变量
    if len(sys.argv) > 2:
        chat_id = sys.argv[2]
    else:
        chat_id = CHAT_ID

    if chat_id:
        print(f"📨 目标群 Chat ID: {chat_id}")
    else:
        print("🔍 未指定群，将自动选择...")
        groups = list_groups(token)
        if groups:
            print(f"📋 机器人所在群 ({len(groups)} 个):")
            for g in groups:
                print(f"   - {g['name']} ({g['chat_id']})")
        else:
            print("⚠️  机器人不在任何群中。请将机器人拉入目标群聊。")
            print("   飞书中：打开目标群 → 群设置 → 群机器人 → 添加机器人 → 选择你的应用")

    mode = sys.argv[1] if len(sys.argv) > 1 else "test"

    if mode == "test":
        msg = "🤖 Hermes 跨境电商 Agent 飞书连接测试成功 🎉"
        result = send_text_message(token, msg, chat_id=chat_id)
        msg_id = result.get("data", {}).get("message_id", "?")
        print(f"✅ 测试消息发送成功! message_id={msg_id}")

    elif mode == "report":
        today = __import__("datetime").date.today().isoformat()
        report_path = ROOT / "outputs" / "reports" / f"{today}-daily-report.md"
        if not report_path.exists():
            print(f"❌ 报告文件不存在: {report_path}")
            print(f"   先生成日报再推送。运行: python scripts/run_daily_report.py")
            sys.exit(1)

        text = report_path.read_text(encoding="utf-8")
        if len(text) > 1900:
            text = text[:1900] + "\n\n...(篇幅过长，详见文件)"

        result = send_text_message(token, text, chat_id=chat_id)
        msg_id = result.get("data", {}).get("message_id", "?")
        print(f"✅ 日报发送成功! message_id={msg_id}")

    else:
        print(f"❌ 未知模式: {mode}")
        print("用法:")
        print("  python feishu_sender.py test")
        print("  python feishu_sender.py test oc_xxx")
        print("  python feishu_sender.py report")
        print("  python feishu_sender.py report oc_xxx")


if __name__ == "__main__":
    main()
