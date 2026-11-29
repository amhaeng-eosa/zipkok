"""SAFE 코드(주소 토큰) 발급.

SAFE 코드는 실주소 대신 거래 상대와 플랫폼에 주는 1회용 랜덤 값이다.
- 주소나 지역 정보를 전혀 담지 않는다 (암호문도 아님).
- 형식: SAFE-XXXX-XXXX-XXXX-XXXX (영숫자 16자리)
- 문자 32종: 숫자 2~9 + 영문 대문자(I, O 제외) → 0/O, 1/I 혼동 방지
- 엔트로피: 16자리 × 5비트 = 80비트 (경우의 수 32^16 ≈ 1.2 × 10^24)
  OWASP 기준(세션 식별자 최소 64비트)을 넘기기 위해 2026-11-28 8자리(40비트)에서 늘렸다.
  SAFE 코드는 사람이 입력하지 않고 플랫폼이 버튼·링크로 전달하므로 길어져도 불편하지 않다.
- 중복 확인(DB UNIQUE + 재발급)은 DB를 다루는 service 계층에서 한다.
"""

import secrets

# 혼동문자(0, O, 1, I)를 뺀 32종 문자
ALPHABET = "23456789ABCDEFGHJKLMNPQRSTUVWXYZ"
CODE_LENGTH = 16  # 32종 문자 16자리 = 80비트


def generate_safe_code() -> str:
    """SAFE-XXXX-XXXX-XXXX-XXXX 형식의 랜덤 코드를 만든다.

    random 모듈이 아니라 secrets 모듈을 쓴다.
    secrets는 암호학적으로 안전한 난수라 다음 값을 예측할 수 없다.
    """
    chars = "".join(secrets.choice(ALPHABET) for _ in range(CODE_LENGTH))
    groups = [chars[i:i + 4] for i in range(0, CODE_LENGTH, 4)]
    return "SAFE-" + "-".join(groups)
