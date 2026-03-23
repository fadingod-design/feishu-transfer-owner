# 飞书文档所有权转移工具

自动将飞书文档的所有权转移给指定用户。

## 安装

```bash
# 克隆或下载到 OpenClaw skills 目录
git clone https://github.com/fadingod-design/feishu-transfer-owner.git
```

## 配置

### 方式一：环境变量

创建 `.feishu-env` 文件：

```
FEISHU_APP_ID=cli_xxx
FEISHU_APP_SECRET=your_secret
FEISHU_DEFAULT_USER_OPENID=ou_xxx
```

### 方式二：OpenClaw 配置

在 `~/.openclaw-autoclaw/openclaw.json` 中配置：

```json
{
  "channels": {
    "feishu": {
      "accounts": {
        "default": {
          "appId": "cli_xxx",
          "appSecret": "your_secret"
        }
      }
    }
  }
}
```

## 使用

```bash
# 转移给默认用户
python transfer_owner.py <doc_token>

# 转移给指定用户
python transfer_owner.py <doc_token> <user_openid>
```

## 权限要求

飞书应用需要开通以下权限：
- `docs:permission.member:transfer` - 转移云文档所有权

## 文档类型

| type | 说明 |
|------|------|
| docx | 新版文档 |
| sheet | 电子表格 |
| bitable | 多维表格 |
| folder | 文件夹 |
| file | 云空间文件 |

## 许可证

MIT
