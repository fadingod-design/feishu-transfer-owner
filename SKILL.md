---
name: feishu-transfer-owner
description: |
  飞书文档所有权转移工具。当用户提到"转移管理权"、"文档所有者"、"转移权限"时激活。
---

# 飞书文档所有权转移

自动将飞书文档的所有权转移给指定用户。

## 使用场景

- 创建文档后转移给用户
- 批量转移文档权限
- 修复文档所有者问题

## 配置

在 `~/.openclaw-autoclaw/openclaw.json` 中配置飞书应用：

```json
{
  "channels": {
    "feishu": {
      "accounts": {
        "default": {
          "appId": "your_app_id",
          "appSecret": "your_app_secret"
        }
      }
    }
  }
}
```

或创建 `.env` 文件：

```
FEISHU_APP_ID=your_app_id
FEISHU_APP_SECRET=your_app_secret
FEISHU_DEFAULT_USER_OPENID=ou_xxx
```

## API 调用

```
POST /open-apis/drive/v1/permissions/:token/members/transfer_owner
    ?type=docx
    &remove_old_owner=false
    &old_owner_perm=full_access
```

## 参数说明

| 参数 | 说明 |
|------|------|
| token | 文档 token |
| type | 文档类型：docx/sheet/bitable/folder |
| member_type | openid/email/userid |
| member_id | 用户标识 |
| remove_old_owner | 是否移除原所有者权限 |
| old_owner_perm | 原所有者保留权限：view/edit/full_access |

## 示例用法

```bash
# 转移文档给默认用户
python transfer_owner.py FWVfd4DlqoKcesxCJtXc7YPPnxf

# 转移给指定用户
python transfer_owner.py FWVfd4DlqoKcesxCJtXc7YPPnxf ou_xxx
```

## 权限要求

需要 `docs:permission.member:transfer` 权限。

## 错误码

| 错误码 | 说明 |
|--------|------|
| 1063001 | 参数异常 |
| 1063002 | 权限不足（需要文档所有者权限） |
| 1063003 | 非法操作 |
| 1063005 | 文档已删除 |
