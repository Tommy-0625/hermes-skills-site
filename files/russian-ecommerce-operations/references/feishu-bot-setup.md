# Feishu / Lark Bot Setup Checklist

> 实战记录：Hermes 连接飞书机器人的完整流程与常见踩坑点

## 前置条件

- 飞书企业账号（个人版限制较多）
- 飞书开放平台开发者权限

## 标准流程

### 1. 创建飞书应用

打开 https://open.feishu.cn/app → 创建企业自建应用

### 2. 添加机器人能力

**这是最容易漏掉的步骤！**

应用创建后不会自动有机器人能力，需要手动添加：
- 左侧 → **添加应用能力** → **机器人** → 点击添加
- 如果没有这个步骤，API 调用会返回 `"app do not have bot"` 错误

### 3. 获取凭证

- 左侧 → **凭证与基础信息**
- **App ID**（格式：`cli_xxxxxxxxxxxxxxx`）
- **App Secret**（格式：32位字母数字混合）

### 4. 权限管理

左侧 → **权限管理** → 搜索添加：

| 权限 | 用途 | 是否必须 |
|------|------|---------|
| `im:message` | 收发消息 | ✅ 必须 |
| `im:chat` | 查询群/群聊 | ✅ 必须 |
| `contact:user.employee_id:readonly` | 读取用户信息 | ✅ 推荐 |

### 5. 事件配置

左侧 → **事件与回调** → 添加事件：
- **`im.message.receive_v1`** — 接收用户消息（双向聊天的核心）

注意：WebSocket 模式不需要配置回调 URL，只需要添加事件即可。

### 6. 发布版本

左侧 → **版本管理与发布** → 创建版本 → 审批通过

**审批相关：**
- 企业自建应用需要企业管理员审批
- 飞书管理后台：https://www.feishu.cn/admin → 应用管理 → 待审核
- 组织外部用户（个人开发者）可能需要联系飞书技术支持

### 7. 拉机器人进群

在飞书 App 中：
1. 进入目标群 → 右上角 **...** → **群设置** → **群机器人**
2. 搜索应用名称 → 添加

## 状态码速查

| 状态码 | 含义 | 处理 |
|--------|------|------|
| `0` | 成功 | - |
| `11205` | app do not have bot | ❌ 未添加机器人能力 → 步骤 2 |
| `232025` | Bot ability is not activated | ❌ 未发布或审核未通过 → 步骤 6 |
| `232034` | The app is unavailable or inactive in the tenant | ❌ 未发布或审核未通过 → 步骤 6 |
| `99991663` | bot not in chat | ❌ 机器人未加入群聊 → 步骤 7 |

## API 测试命令

```bash
# 获取 tenant_access_token
curl -s -X POST "https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal" \
  -H "Content-Type: application/json" \
  -d '{"app_id":"你的APP_ID","app_secret":"你的APP_SECRET"}'

# 查机器人信息
curl -s -H "Authorization: Bearer $TOKEN" \
  "https://open.feishu.cn/open-apis/bot/v3/info"

# 查群列表
curl -s -H "Authorization: Bearer $TOKEN" \
  "https://open.feishu.cn/open-apis/im/v1/chats?page_size=20"

# 发送消息
curl -s -X POST "https://open.feishu.cn/open-apis/im/v1/messages?receive_id_type=chat_id" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"receive_id":"群chat_id","msg_type":"text","content":"{\"text\":\"Hello\"}"}'
```

## 注意事项

- 刷新 token 不需要每次都新建，同一个 `tenant_access_token` 有效期 2 小时
- 飞书 API 对 content 字段要求**序列化两次**的 JSON 字符串（外层有转义引号）
- `oc_` 开头的是会话/单聊 ID，`oc_` 可以同时作为 chat_id 或 open_id 使用
- 群聊中机器人只在 @被提及 时回复（默认配置）
