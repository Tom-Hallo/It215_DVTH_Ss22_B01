import json
import os

from fastapi.testclient import TestClient

if os.path.exists("devconnect.db"):
    os.remove("devconnect.db")

from main import app

client = TestClient(app)
log_lines = []


def log(title, response):
    line = f"\n===== {title} =====\nStatus code: {response.status_code}\nResponse body: {json.dumps(response.json(), indent=2, ensure_ascii=False)}\n"
    print(line)
    log_lines.append(line)


register_payload = {"username": "yay_dev", "password": "SecurePass123"}
resp = client.post("/api/register", json=register_payload)
log("1. Đăng ký tài khoản thành công (POST /api/register)", resp)

resp = client.post("/api/register", json=register_payload)
log("2. Đăng ký trùng username (POST /api/register)", resp)

login_payload = {"username": "yay_dev", "password": "SecurePass123"}
resp = client.post("/api/login", json=login_payload)
log("3. Đăng nhập thành công, nhận JWT (POST /api/login)", resp)
access_token = resp.json()["access_token"]

wrong_login_payload = {"username": "yay_dev", "password": "wrong_password"}
resp = client.post("/api/login", json=wrong_login_payload)
log("4. Đăng nhập sai mật khẩu (POST /api/login)", resp)

resp = client.get("/api/profile", headers={"Authorization": f"Bearer {access_token}"})
log("5. Gọi API /profile với JWT hợp lệ (GET /api/profile)", resp)

resp = client.get("/api/profile", headers={"Authorization": "Bearer invalid.token.here"})
log("6. Gọi API /profile với JWT không hợp lệ (GET /api/profile)", resp)

resp = client.get("/api/profile")
log("7. Gọi API /profile khi không có token (GET /api/profile)", resp)

with open("test_log.txt", "w", encoding="utf-8") as f:
    f.write("KET QUA TEST API - DEVCONNECT AUTHENTICATION SYSTEM\n")
    f.writelines(log_lines)

if os.path.exists("devconnect.db"):
    os.remove("devconnect.db")

print("\nĐã ghi kết quả vào test_log.txt")
