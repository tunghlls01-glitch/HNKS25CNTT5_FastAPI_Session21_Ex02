from datetime import datetime, timezone, timedelta
from jose import jwt, ExpiredSignatureError, JWTError

KEY = "TUNGNE"
ALG = "HS256"
def create_access_token(data: dict, expires_minutes: int) -> str:
    payload = data.copy()
    now = datetime.now(timezone.utc)
    payload["exp"] = now + timedelta(minutes=expires_minutes)
    return jwt.encode(payload, KEY, algorithm=ALG)


def decode_access_token(token: str) -> dict:
    try:
        return jwt.decode(token,KEY,algorithms=[ALG])
    except ExpiredSignatureError:
        raise Exception("Token đã hết hạn")
    except JWTError:
        raise Exception("Token không hợp lệ")

token = create_access_token(
    data={
        "sub": "student01@gmail.com",
        "user_id": 1,
        "role": "student"
    },
    expires_minutes=30
)
print(token)
print(decode_access_token(token))

"""
Câu 1:
3 phần: Header,Payload,Signature
Câu 2:
Không, JWT thông thường chỉ Base64URL encode Header và Payload, chứ không mã hóa để che giấu nội dung hay hiểu đơn giản là encode
Câu 3:
Signature giúp hệ thống phát hiện JWT có bị thay đổi hay không, xác thực tính toàn vẹn và chữ ký của token.
Câu 4:
người dùng tự sửa trường role trong Payload dẫn đến chữ ký không khớp và báo lỗi.
"""