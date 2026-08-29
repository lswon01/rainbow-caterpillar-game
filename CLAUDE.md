# 무지개 애벌레 놀이터 작업 지침

- 라이브: https://lswon01.github.io/rainbow-caterpillar-game/
- 저장소: https://github.com/lswon01/rainbow-caterpillar-game
- 배포: `main` 브랜치 루트를 GitHub Pages가 직접 서비스

`index.html` 하나에 HTML·CSS·Canvas 게임 로직이 모두 있다. 빌드 도구와 외부 라이브러리를 추가하지 않는다.

핵심 원칙:
- 어린이가 혼자 사용해도 광고·결제·채팅·계정·외부 전송이 없어야 한다.
- 실패 문구는 처벌이나 죽음 대신 휴식·재도전을 사용한다.
- 터치 영역과 글자는 모바일에서 충분히 크게 유지한다.
- 캐릭터와 화면은 참고 앱의 상표·그래픽을 복제하지 않는다.
- 수정 후 `python check.py`로 구조와 금지 요소를 확인한다.
