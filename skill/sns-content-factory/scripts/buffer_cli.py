#!/usr/bin/env python3
"""buffer-cli — SSOT(BUFFER_API_KEY) → Buffer MCP 서버(mcp.buffer.com/mcp) JSON-RPC 직접 호출.
mcp-remote(대화형 MCP 클라이언트) 없이 CLI/cron에서 Buffer 조작·발행.
토큰은 환경변수에서만 읽는다 — 인자/코드/로그 노출 금지.

사용:
  source ~/.env.central/load.sh
  python3 buffer_cli.py account
  python3 buffer_cli.py channels
  python3 buffer_cli.py post --channel <channelId> --text "내용" [--at 2026-06-16T09:00:00+09:00]
"""
import os, sys, json, ssl, urllib.request, urllib.error, argparse

try:
    import certifi
    CTX = ssl.create_default_context(cafile=certifi.where())
except Exception:
    CTX = ssl.create_default_context()

TOKEN = os.environ.get("BUFFER_API_KEY") or os.environ.get("BUFFER_ACCESS_TOKEN")
if not TOKEN:
    sys.exit("❌ BUFFER_API_KEY 없음 — 먼저:  source ~/.env.central/load.sh")

URL = "https://mcp.buffer.com/mcp"
_id = 0

def rpc(method, params=None):
    global _id; _id += 1
    body = json.dumps({"jsonrpc": "2.0", "id": _id, "method": method, "params": params or {}}).encode()
    req = urllib.request.Request(URL, data=body, headers={
        "Authorization": f"Bearer {TOKEN}",
        "Content-Type": "application/json",
        "Accept": "application/json, text/event-stream",
    })
    with urllib.request.urlopen(req, timeout=40, context=CTX) as r:
        txt = r.read().decode()
    s = txt.lstrip()
    if s.startswith("{"):
        return json.loads(s)
    for line in txt.splitlines():          # SSE 형식 대응
        line = line.strip()
        if line.startswith("data:"):
            return json.loads(line[5:].strip())
    return json.loads(txt)

def tool(name, args=None):
    r = rpc("tools/call", {"name": name, "arguments": args or {}})
    if "error" in r:
        raise RuntimeError(r["error"])
    parts = []
    for x in r.get("result", {}).get("content", []):
        if x.get("type") == "text":
            t = x.get("text", "")
            try: parts.append(json.loads(t))
            except Exception: parts.append(t)
    return parts[0] if len(parts) == 1 else parts

def org_id():
    acc = tool("get_account")
    orgs = acc.get("organizations") if isinstance(acc, dict) else None
    return (orgs[0].get("id") if orgs else None), acc

def cmd_account(a):
    _, acc = org_id()
    print(json.dumps(acc, ensure_ascii=False, indent=2)[:2000])

def cmd_channels(a):
    oid, _ = org_id()
    r = tool("list_channels", {"organizationId": oid} if oid else {})
    chans = r if isinstance(r, list) else r.get("channels", r)
    print(json.dumps(chans, ensure_ascii=False, indent=2)[:2500])

def cmd_post(a):
    # 실제 스키마: required channelId, schedulingType / mode: addToQueue|shareNow / dueAt 예약
    args = {"channelId": a.channel, "schedulingType": "automatic", "text": a.text}
    if getattr(a, "video", None):
        args["assets"] = [{"video": {"url": a.video}}]   # 영상 공개 direct URL
    if getattr(a, "reel", False):                        # 인스타 릴스 (type+피드공유 필수)
        args["metadata"] = {"instagram": {"type": "reel", "shouldShareToFeed": True}}
    if a.draft:
        args["saveToDraft"] = True                 # 초안(안전 테스트용)
    elif a.now:
        args["mode"] = "shareNow"                  # 즉시 발행
    elif a.at:
        args["mode"] = "customScheduled"            # 특정 시각 예약
        args["dueAt"] = a.at                        # ISO8601+09:00
    else:
        args["mode"] = "addToQueue"                # 기본: Buffer 큐
    print(json.dumps(tool("create_post", args), ensure_ascii=False, indent=2)[:1500])

def main():
    p = argparse.ArgumentParser(prog="buffer_cli")
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("account")
    sub.add_parser("channels")
    pp = sub.add_parser("post")
    pp.add_argument("--channel", required=True)
    pp.add_argument("--text", required=True)
    pp.add_argument("--at", help="예약 시각 ISO8601+09:00")
    pp.add_argument("--now", action="store_true", help="즉시 발행 (shareNow)")
    pp.add_argument("--draft", action="store_true", help="초안 저장 (안전 테스트)")
    pp.add_argument("--video", help="영상 공개 direct URL (assets 첨부)")
    pp.add_argument("--reel", action="store_true", help="인스타 릴스로 발행")
    a = p.parse_args()
    {"account": cmd_account, "channels": cmd_channels, "post": cmd_post}[a.cmd](a)

if __name__ == "__main__":
    try:
        main()
    except urllib.error.HTTPError as e:
        sys.exit(f"HTTP {e.code}: {e.read().decode()[:300]}")
    except Exception as e:
        sys.exit(f"오류: {e}")
