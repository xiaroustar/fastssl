"""
阶段 2：验证证书

用法：
    py example_step2_verify.py <order_id>

不传 order_id 时使用下方默认值。
"""

import sys
from fastssl import FastSSLClient

client = FastSSLClient(api_key="xssl_9b3ae12dc3dcf21ae64f8e22646f225f573f86df31d9545d")

# 从命令行读取，或直接写死
order_id = sys.argv[1] if len(sys.argv) > 1 else "XSSL799BF68FA3724283"

# 触发 CA 校验域名权属
verify = client.verify_certificate(order_id)

if not verify.get("success"):
    raise SystemExit(f"请求失败：{verify.get('message')}")

data = verify.get("data", {})

if data.get("verified"):
    print(f"✓ 验证通过，证书已签发，状态：{data.get('status')}")
    print(f"  到期时间：{data.get('expires_at')}")
    print(f"  运行 step3_get.py 获取证书内容：py example_step3_get.py {order_id}")
else:
    print(f"✗ 验证未通过，状态：{data.get('status')}")
    print("请按以下 challenge 记录继续配置后重试 (若解析添加成功请稍等几分钟和再尝试）：")
    for r in data.get("challenge", []):
        print(f"  {r.get('auth_type')} | {r.get('host_record')} = {r.get('value')}")
