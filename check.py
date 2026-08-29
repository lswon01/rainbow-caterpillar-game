from pathlib import Path

p = Path(__file__).with_name("index.html")
s = p.read_text(encoding="utf-8")
required = ["<canvas", "pointerdown", "requestAnimationFrame", "localStorage", "놀이 시작!", "pageshow", "visibilitychange"]
for token in required:
    assert token in s, f"필수 요소 누락: {token}"
for forbidden in ["http://", "https://", "fetch(", "WebSocket", "payment", "광고 보기"]:
    assert forbidden not in s, f"외부 연결/금지 요소 발견: {forbidden}"
assert s.count("<section") == s.count("</section>"), "section 태그 불균형"
assert "user-scalable=no" in s and "touch-action:none" in s, "모바일 터치 설정 누락"
print("OK: 어린이용 모바일 게임 구조 검증 통과")
