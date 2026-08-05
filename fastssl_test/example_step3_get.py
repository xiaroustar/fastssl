"""
阶段 3：获取证书内容 / 下载 ZIP

用法：
    py example_step3_get.py <order_id>

不传 order_id 时使用下方默认值。
"""

import sys
from fastssl import FastSSLClient

client = FastSSLClient(api_key="xssl_9b3ae12dc3dcf21ae64f8e22646f225f573f86df31d9545d")

order_id = sys.argv[1] if len(sys.argv) > 1 else "XSSL799BF68FA3724283"

# 1. 获取证书 PEM / Bundle / 私钥
cert = client.get_certificate(order_id)

if not cert.get("success"):
    raise SystemExit(f"获取失败：{cert.get('message')}")

data = cert["data"]
print(f"订单：{data.get('order_id')}")
print(f"域名：{data.get('domain')}")
print(f"状态：{data.get('status')}")
print(f"到期：{data.get('expires_at')}")

print("\n证书（certificate）：")
print(data.get("certificate", ""))
print("\n证书链（certificate_bundle）：")
print(data.get("certificate_bundle", ""))
print("\n私钥（private_key）：")
print(data.get("private_key", ""))

# 2. 也可下载 ZIP 包（取消注释即可）
# client.download_certificate(order_id, f"{data.get('domain')}.zip")
# print(f"\nZIP 已下载到 {data.get('domain')}.zip")
