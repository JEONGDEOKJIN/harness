#!/usr/bin/env python3
"""slack_bot.py — Slack 광고 보고서 봇 (phase3.5 로컬 데모).

흐름 (계획서 §3·§4·§7):
  /report (슬래시 커맨드)
    → ack() 즉시 → views_open(모달: 시작일·종료일 datepicker)
    → view_submission ack() → "📊 생성 중…" 메시지
    → 백그라운드 thread에서 phase3 엔진 build_finalresult_bq.build_full(start, end)
    → files_upload_v2 로 .xlsx 업로드 (실패 시 같은 채널에 사유 회신)

설계 원칙
  - RULE-4: 보고서 엔진(phase3 pipeline) 무수정. 본 봇은 채널 레이어만 담당하고
    build_full()을 import 호출만 한다.
  - 연결: Socket Mode (공개 URL 불필요 → 로컬/WSL 데모 적합).
  - 토큰/키는 환경변수로만 받는다(.env 또는 export). 문서·공유폴더에 쓰지 않는다.

필요 환경변수
  SLACK_BOT_TOKEN           : xoxb- (commands, chat:write, files:write)
  SLACK_APP_TOKEN           : xapp- (connections:write, Socket Mode)
  GOOGLE_APPLICATION_CREDENTIALS : BigQuery 서비스계정 JSON (없으면 bq.DEFAULT_KEY 사용)
  PIPELINE_DIR (선택)        : phase3 pipeline 경로 오버라이드

⚠️ 로컬 데모 한계 (계획서 §15.6)
  - 노트북/WSL 종료·절전 시 봇 다운.
  - daemon thread는 프로세스 재시작 시 진행 중 작업을 유실한다(재요청 필요).
  - PII 유지 파일럿: 비공개 채널 + 본인 한정 + 테스트 후 파일 삭제.
"""
from __future__ import annotations

import json
import os
import sys
import threading
import traceback
from datetime import date, datetime

# ── .env 로드 (선택) ─────────────────────────────────────────────
try:
    from dotenv import load_dotenv
    load_dotenv(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env"))
except Exception:
    pass

# ── phase3 엔진 경로 등록 (RULE-4: import만, 무수정) ──────────────
_HERE = os.path.dirname(os.path.abspath(__file__))
_PARENT = os.path.dirname(_HERE)
PIPELINE_DIR = os.environ.get(
    "PIPELINE_DIR",
    os.path.join(_PARENT, "TSK-phase3-raw데이터-API자동수집-260531", "pipeline"),
)

# 기본 날짜 (모달 initial_date). 캠페인 시작 = 3/23.
DEFAULT_START = date(2026, 3, 23)
FALLBACK_END = date(2026, 5, 31)  # latest_status 조회 실패 시 폴백

MODAL_CALLBACK_ID = "report_modal"


# ── 엔진 lazy import (BigQuery import 비용을 봇 기동 시점에만) ─────
def _load_engine():
    if PIPELINE_DIR not in sys.path:
        sys.path.insert(0, PIPELINE_DIR)
    import bq  # noqa: E402
    import build_finalresult_bq  # noqa: E402
    return bq, build_finalresult_bq


def _detect_latest_end(bq_mod) -> date:
    """BigQuery 소스별 최신 적재일 중 가장 최근 날짜를 모달 기본 종료일로.

    봇 기동 시 1회만 호출(계획서 §14.6: 모달 open 경로에서 BQ 조회 금지 → 캐시).
    실패하면 FALLBACK_END.
    """
    try:
        client = bq_mod.get_client()
        sources = [
            (bq_mod.NAVER_TABLE, "date"),
            (bq_mod.META_TABLE, "date"),
            (bq_mod.GOOGLE_CAMPAIGN_STATS, "segments_date"),
        ]
        maxes = []
        for table, col in sources:
            rows = bq_mod.query_rows(f"SELECT MAX({col}) mx FROM `{table}`", client=client)
            if rows and rows[0]["mx"]:
                maxes.append(rows[0]["mx"])
        return max(maxes) if maxes else FALLBACK_END
    except Exception:
        traceback.print_exc()
        return FALLBACK_END


def _build_modal(channel_id: str, user_id: str, default_end: date) -> dict:
    """시작일·종료일 datepicker 모달 (input 블록만 state.values에 포함)."""
    return {
        "type": "modal",
        "callback_id": MODAL_CALLBACK_ID,
        "private_metadata": json.dumps({"channel": channel_id, "user": user_id}),
        "title": {"type": "plain_text", "text": "광고 보고서 생성"},
        "submit": {"type": "plain_text", "text": "생성"},
        "close": {"type": "plain_text", "text": "취소"},
        "blocks": [
            {
                "type": "section",
                "text": {
                    "type": "mrkdwn",
                    "text": "기간을 선택하면 *BigQuery 실값* 기반 광고 보고서(.xlsx)를 생성해 이 채널에 올립니다.",
                },
            },
            {
                "type": "input",
                "block_id": "start_block",
                "label": {"type": "plain_text", "text": "시작일"},
                "element": {
                    "type": "datepicker",
                    "action_id": "start_date",
                    "initial_date": DEFAULT_START.isoformat(),
                    "placeholder": {"type": "plain_text", "text": "시작일 선택"},
                },
            },
            {
                "type": "input",
                "block_id": "end_block",
                "label": {"type": "plain_text", "text": "종료일"},
                "element": {
                    "type": "datepicker",
                    "action_id": "end_date",
                    "initial_date": default_end.isoformat(),
                    "placeholder": {"type": "plain_text", "text": "종료일 선택"},
                },
            },
        ],
    }


def _parse_iso(s: str) -> date:
    return datetime.strptime(s, "%Y-%m-%d").date()


def build_app():
    """Slack Bolt App 구성. 토큰은 환경변수에서 읽는다."""
    from slack_bolt import App

    bot_token = os.environ.get("SLACK_BOT_TOKEN")
    if not bot_token:
        sys.exit("[오류] SLACK_BOT_TOKEN(xoxb-) 환경변수가 없습니다. (.env 또는 export)")

    app = App(token=bot_token)
    bq_mod, engine = _load_engine()

    # 모달 기본 종료일: 기동 시 1회 BQ 조회 후 캐시 (모달 open은 즉시 ack)
    cached_end = {"value": _detect_latest_end(bq_mod)}
    print(f"[init] 모달 기본 종료일 = {cached_end['value']} (BigQuery 최신 적재일)")

    # ── 1) 슬래시 커맨드 → 모달 ──────────────────────────────────
    @app.command("/report")
    def open_modal(ack, body, client, logger):
        ack()  # 3초 내
        try:
            client.views_open(
                trigger_id=body["trigger_id"],
                view=_build_modal(
                    channel_id=body["channel_id"],
                    user_id=body["user_id"],
                    default_end=cached_end["value"],
                ),
            )
        except Exception:
            logger.exception("views_open 실패")

    # ── 2) 모달 제출 → 검증 → ack → 백그라운드 생성 ──────────────
    @app.view(MODAL_CALLBACK_ID)
    def handle_submit(ack, body, client, logger):
        vals = body["view"]["state"]["values"]
        try:
            start = _parse_iso(vals["start_block"]["start_date"]["selected_date"])
            end = _parse_iso(vals["end_block"]["end_date"]["selected_date"])
        except (KeyError, TypeError):
            ack(response_action="errors",
                errors={"start_block": "시작일과 종료일을 모두 선택하세요."})
            return

        if start > end:
            ack(response_action="errors",
                errors={"end_block": "종료일이 시작일보다 빠릅니다."})
            return

        ack()  # 3초 내 (모달 닫힘)

        meta = json.loads(body["view"]["private_metadata"])
        channel = meta["channel"]
        user = meta["user"]

        try:
            client.chat_postMessage(
                channel=channel,
                text=f"📊 *{start} ~ {end}* 광고 보고서 생성 중… (예상 1분)",
            )
        except Exception:
            logger.exception("생성중 메시지 실패")

        threading.Thread(
            target=_run_report,
            args=(client, engine, channel, user, start, end, logger),
            daemon=True,
        ).start()

    return app


def _run_report(client, engine, channel, user, start: date, end: date, logger):
    """백그라운드: 엔진 실행 → 업로드. 모든 실패는 채널에 사유 회신(계획서 §7 보완)."""
    try:
        out, gdays = engine.build_full(start, end)
    except Exception as e:
        logger.exception("build_full 실패")
        _safe_post(client, channel,
                   f"❌ 보고서 생성 실패: `{type(e).__name__}: {e}`", logger)
        return

    # openpyxl은 수식 캐시값을 비워 저장 → 비Excel 뷰어(Slack 미리보기 등)에서 대시보드가 빈칸.
    try:
        import recalc
        _, n = recalc.recalc_to_values(out)
        logger.info(f"recalc: 수식 {n}개 → 값")
    except Exception:
        logger.exception("recalc 실패 - 수식 그대로 업로드(Excel에서는 정상 표시)")

    note = "" if gdays else "\n⚠️ 구글 백필 미완료 구간은 0 처리되었습니다."
    try:
        client.files_upload_v2(
            channel=channel,
            file=out,
            filename=os.path.basename(out),
            title=os.path.basename(out),
            initial_comment=f"✅ *{start} ~ {end}* 광고 보고서입니다.{note}",
        )
    except Exception as e:
        logger.exception("files_upload_v2 실패")
        # 채널 업로드 실패 시 요청자 DM으로 폴백 안내
        _safe_post(
            client, channel,
            f"❌ 파일 업로드 실패: `{type(e).__name__}: {e}`\n"
            f"봇이 이 채널 멤버인지 확인하세요 (`/invite @봇이름`). 생성된 파일: `{out}`",
            logger,
        )


def _safe_post(client, channel, text, logger):
    try:
        client.chat_postMessage(channel=channel, text=text)
    except Exception:
        logger.exception("실패 메시지 회신도 실패")


def main():
    from slack_bolt.adapter.socket_mode import SocketModeHandler

    app_token = os.environ.get("SLACK_APP_TOKEN")
    if not app_token:
        sys.exit("[오류] SLACK_APP_TOKEN(xapp-) 환경변수가 없습니다. (.env 또는 export)")

    app = build_app()
    print("[start] Slack Socket Mode 연결 중… (Ctrl+C 종료)")
    SocketModeHandler(app, app_token).start()


if __name__ == "__main__":
    main()
