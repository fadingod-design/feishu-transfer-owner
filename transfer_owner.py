#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
飞书文档所有权转移工具

用法:
    python transfer_owner.py <doc_token> [user_openid]

如果不指定 user_openid，默认转移给配置的默认用户。
"""

import json
import sys
import urllib.request
import os

# 配置路径
CONFIG_PATH = os.path.expanduser("~/.openclaw-autoclaw/openclaw.json")
ENV_PATH = os.path.expanduser("~/.openclaw-autoclaw/.feishu-env")

def load_env():
    """加载环境变量"""
    if os.path.exists(ENV_PATH):
        with open(ENV_PATH, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith('#') and '=' in line:
                    key, value = line.split('=', 1)
                    os.environ.setdefault(key.strip(), value.strip())

def load_config():
    """加载飞书应用配置"""
    # 优先从环境变量读取
    app_id = os.environ.get('FEISHU_APP_ID', '')
    app_secret = os.environ.get('FEISHU_APP_SECRET', '')
    
    if app_id and app_secret:
        return app_id, app_secret
    
    # 从 openclaw.json 读取
    try:
        with open(CONFIG_PATH, 'r', encoding='utf-8') as f:
            config = json.load(f)
        feishu_config = config.get('channels', {}).get('feishu', {})
        accounts = feishu_config.get('accounts', {}).get('default', {})
        return accounts.get('appId', ''), accounts.get('appSecret', '')
    except Exception as e:
        print(f"[Error] 加载配置失败: {e}")
        return None, None

def get_default_user():
    """获取默认用户 OpenID"""
    return os.environ.get('FEISHU_DEFAULT_USER_OPENID', '')

def get_tenant_token(app_id, app_secret):
    """获取 tenant_access_token"""
    url = "https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal"
    data = json.dumps({
        "app_id": app_id,
        "app_secret": app_secret
    }).encode('utf-8')
    
    req = urllib.request.Request(
        url,
        data=data,
        headers={"Content-Type": "application/json"},
        method='POST'
    )
    
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            result = json.loads(resp.read().decode('utf-8'))
            if result.get('code') == 0:
                return result.get('tenant_access_token')
            else:
                print(f"[Error] 获取token失败: {result.get('msg')}")
                return None
    except Exception as e:
        print(f"[Error] 请求失败: {e}")
        return None

def transfer_owner(doc_token, user_openid, doc_type="docx"):
    """转移文档所有权"""
    load_env()  # 加载环境变量
    app_id, app_secret = load_config()
    
    if not app_id or not app_secret:
        print("[Error] 缺少飞书应用配置")
        print("请设置环境变量 FEISHU_APP_ID 和 FEISHU_APP_SECRET")
        return False
    
    token = get_tenant_token(app_id, app_secret)
    if not token:
        return False
    
    url = (
        f"https://open.feishu.cn/open-apis/drive/v1/permissions/{doc_token}"
        f"/members/transfer_owner?type={doc_type}"
        f"&remove_old_owner=false&old_owner_perm=full_access"
    )
    
    data = json.dumps({
        "member_type": "openid",
        "member_id": user_openid
    }).encode('utf-8')
    
    req = urllib.request.Request(
        url,
        data=data,
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json"
        },
        method='POST'
    )
    
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            result = json.loads(resp.read().decode('utf-8'))
            if result.get('code') == 0:
                print(f"[Success] 文档所有权已转移")
                return True
            else:
                print(f"[Error] 转移失败: {result.get('msg')} (code: {result.get('code')})")
                return False
    except urllib.error.HTTPError as e:
        print(f"[Error] HTTP {e.code}: {e.reason}")
        return False
    except Exception as e:
        print(f"[Error] 请求失败: {e}")
        return False

def main():
    if len(sys.argv) < 2:
        print("用法: python transfer_owner.py <doc_token> [user_openid]")
        print("示例: python transfer_owner.py FWVfd4DlqoKcesxCJtXc7YPPnxf")
        sys.exit(1)
    
    doc_token = sys.argv[1]
    
    # 获取用户 openid
    if len(sys.argv) > 2:
        user_openid = sys.argv[2]
    else:
        user_openid = get_default_user()
        if not user_openid:
            print("[Error] 未指定用户，请设置 FEISHU_DEFAULT_USER_OPENID 或传入参数")
            sys.exit(1)
    
    print(f"[Info] 转移文档 {doc_token}")
    success = transfer_owner(doc_token, user_openid)
    sys.exit(0 if success else 1)

if __name__ == "__main__":
    main()
