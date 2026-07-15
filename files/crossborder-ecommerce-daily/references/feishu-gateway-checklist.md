# Feishu Gateway Setup Checklist

## Prerequisites (Feishu Open Platform)

Open https://open.feishu.cn/app → select your app.

### 1. Enable Bot Capability
- Left menu → **Add Capability** → **Bot** → enable it
- Without this, `bot/v3/info` returns `"app do not have bot"`

### 2. Add Events
- Left menu → **Events & Callbacks** → **Add Event**
- Search and add: `im.message.receive_v1` (required for receiving messages)

### 3. Add Permissions
- Left menu → **Permissions Management**
- Required scopes:
  - `im:message` (send/receive messages)
  - `im:chat` (group chat operations, list groups)

### 4. Security (Dev Mode)
- Left menu → **Security Settings** → **IP Whitelist**
- Set to `0.0.0.0/0` during development

### 5. Publish
- Left menu → **Version Management** → **Create Version**
- Version number (e.g., 1.0.0 → 1.1.0)
- Submit for review
- Enterprise admin approves in Feishu Admin Console → App Management

## Gateway Config

### Install required package
```bash
/Users/dongyue/.hermes-ecom/hermes-agent/venv/bin/pip3 install lark-oapi
```

### `.env` entries:
```
FEISHU_APP_ID=cli_xxxxxxxxxxxxx
FEISHU_APP_SECRET=xxxxxxxxxxxxxxxxxxxxxxxxxx
FEISHU_CONNECTION_MODE=websocket
FEISHU_REQUIRE_MENTION=false
FEISHU_GROUP_POLICY=open
```

### `config.yaml` entries:
```yaml
platforms:
  feishu:
    enabled: true
    extra:
      group_rules:
        default:
          policy: open
```

## Startup

```bash
hermes gateway restart
hermes gateway status
```

Check logs:
```bash
grep -i feishu ~/.hermes-ecom/logs/gateway.log | tail -10
```

## Verification

1. The bot must be added to the target Feishu group:
   - Open group → ... → Group Settings → Group Bots → Add Bot
2. Send a message @mentioning the bot
3. Check gateway logs for incoming events
4. The bot status from API should show `activate_status: 1` (not 2)

## Status Codes
- `activate_status: 1` = Active (bot works)
- `activate_status: 2` = Not active (need to publish or approve)

## Current Project State (2026-07-08)
- App name: "Hermes助理"
- App ID: `cli_aac7b376c6f8dbc3`
- Status: WebSocket connected successfully after installing `lark-oapi`
- Gateway log shows: "Connected in websocket mode (feishu)"
- The bot is in one group (`oc_e9d58f6c349719e4ecc5cecace4a02c6`)
- Can send AND receive messages via gateway WebSocket
