"""
阶段 1：申请证书 + 获取验证值

输出 order_id（后续阶段需要用到，请保存）
"""

from fastssl import FastSSLClient

client = FastSSLClient(api_key="xssl_9b3ae12dc3dcf21ae64f8e22646f225f573f86df31d9545d")

domain = "*.test.api.xinssl.com"

# 1. 申请证书（创建订单）
order = client.create_certificate(
    certificate_domain=domain,
    channel_type="letsencrypt",   # letsencrypt / google / zerossl
    validation_method="dns",      # dns / file
    days=90,
)

if not order.get("success"):
    raise SystemExit(f"申请失败：{order.get('message')}")

data = order["data"]
order_id = data["order_id"]
print(f"订单已创建：{order_id}")
print(f"品牌：{data.get('brand_name')}")
print(f"验证方式：{data.get('validate')}")

# 2. 获取验证值（DNS TXT 记录 或 文件验证信息）
challenge = client.get_challenge(order_id)

print("\n请按以下记录配置 DNS / 文件：")
for r in challenge.get("data", {}).get("records", []):
    print(f"  类型：{r.get('auth_type')}")
    print(f"  主机记录：{r.get('host_record')}")
    print(f"  完整记录：{r.get('host_full')}")
    print(f"  记录值：{r.get('value')}")
    print()

print(f"配置完成后，运行 step2_verify.py，并传入该 order_id：{order_id}")
