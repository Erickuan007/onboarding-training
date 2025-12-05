from pyngrok import ngrok
import time

# 设置隧道
tunnel = ngrok.connect(8000)

# 显示公网URL
public_url = tunnel.public_url
print(f"\n✨ 公网访问链接已生成：")
print(f"📌 {public_url}/onboarding_player.html")
print(f"\n新员工可以通过此链接访问入职培训视频")
print("\n按 Ctrl+C 退出程序")

# 保持程序运行
try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    print("\n程序已退出")
    ngrok.disconnect(public_url)