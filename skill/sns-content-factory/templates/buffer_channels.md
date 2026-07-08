# Buffer 채널 레지스트리 (참고 스냅샷)

> ⚠️ 채널 ID는 계정 교체·재연결로 바뀝니다. **발행 전 항상 `buffer_cli channels`로 현재 ID를 재확인**하세요.
> 스냅샷: 2026-07-07 (계정: chatsapiens / 인생OS)

| 서비스 | 채널 | 채널 ID | 상태 |
|--------|------|---------|------|
| **youtube** | 인생 OS \| AI 폴라와 함께 | `6a4ced3640483446287c1fd1` | ✅ |
| **threads** | chatsapiens | `6a1bc163c687a22dd444be37` | ✅ |
| **instagram** | chatsapiens | `6a3bd34e5ab6d2f1066829ce` | ✅ |
| tiktok | — | (미연결) | ❌ 필요 시 Buffer에서 연결 |

조직 ID: `buffer_cli account`로 확인 (계정 바뀌면 변경됨).

## 발행 명령 예시
```bash
source ~/.env.central/load.sh
# 즉시/예약/초안
python3 buffer_cli.py post --channel 6a3bd34e5ab6d2f1066829ce --text "..." --at 2026-07-07T18:00:00+09:00
```
