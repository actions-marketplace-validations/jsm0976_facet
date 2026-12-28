#!/usr/bin/env python3
"""Build deterministic Korean long-context needle stress suite (`examples/ko_longctx_v1.jsonl`).

18 prompts across 3 context length tiers (~1.5K, ~2.5K, ~3.5K tokens) and
3 needle positions (early / mid / late) x 2 each, designed to stress
KV-cache quantization (`--kv-cache int8/int4`) in `facet v0.7.0`.
"""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "examples" / "ko_longctx_v1.jsonl"

FILLERS = [
    "시스템 운영팀은 분기별 정기 점검을 통해 데이터베이스 인덱스 단편화, 백업 복구 시간 목표(RTO), 그리고 네트워크 장애 조치 절차를 확인했다.",
    "정보보호 정책에 따라 모든 관리 계정은 다중 인증을 활성화해야 하며 접근 로그는 위변조 방지 저장소에 일정 기간 보관된다.",
    "결제 정산 배치 작업은 매일 새벽 수행되며 실패 건은 자동 재시도 큐에 적재된 뒤 담당자에게 알림이 전송된다.",
    "모델 배포 파이프라인은 단위 테스트, 스키마 검증, 회귀 벤치마크, 단계적 카나리 배포 순서로 진행된다.",
    "클라우드 비용 모니터링 결과 비활성 테스트 클러스터와 오래된 스냅샷을 정리해 월간 사용량을 안정적으로 절감했다.",
    "고객지원 센터는 반복 문의를 분류해 도움말 문서를 개편하고 평균 최초 응답 시간을 단축하는 작업을 병행했다.",
    "법무 검토 문서는 계약 해지 조건, 손해배상 한도, 개인정보 처리 위탁 범위, 관할 법원 조항을 우선 확인한다.",
    "물류 허브에서는 입고 스캔 오류율을 낮추기 위해 바코드 리더 펌웨어를 갱신하고 이중 검수 프로세스를 도입했다.",
    "실험 기록에는 모델 버전, 시드, 하드웨어 사양, 전처리 파라미터, 평가 지표 산식을 함께 남겨 재현성을 확보한다.",
    "API 게이트웨이는 초당 요청 수 제한, 타임아웃 정책, 서킷 브레이커 설정을 통해 하위 서비스 연쇄 장애를 완화한다.",
]

CASES = [
    # (id, tier_label, target_repeats, pos_label, needle_sentence, expected)
    ("LC01", "1.5k", 32, "early", "정기 보안 감사 중 발급된 임시 감사코드는 K-742 입니다.", "K-742"),
    ("LC02", "1.5k", 32, "early", "사내 자산 이관 문서의 공식 승인번호는 M-319 입니다.", "M-319"),
    ("LC03", "1.5k", 32, "mid", "야간 장애 대응팀의 긴급연락망 내선 번호는 4821 입니다.", "4821"),
    ("LC04", "1.5k", 32, "mid", "신규 클러스터 배포에 부여된 검증 태그는 V-904 입니다.", "V-904"),
    ("LC05", "1.5k", 32, "late", "법무팀이 최종 확정한 예외 조항 참조코드는 L-518 입니다.", "L-518"),
    ("LC06", "1.5k", 32, "late", "분기 정산 대사에서 확인된 배치 식별자는 B-673 입니다.", "B-673"),
    ("LC07", "2.5k", 56, "early", "데이터센터 이전 계획의 핵심 체크코드가 D-285 로 지정되었다.", "D-285"),
    ("LC08", "2.5k", 56, "early", "모의 침투 테스트 결과 발행된 티켓 번호는 T-841 입니다.", "T-841"),
    ("LC09", "2.5k", 56, "mid", "의료 데이터 비식별화 작업의 검수 코드는 H-392 입니다.", "H-392"),
    ("LC10", "2.5k", 56, "mid", "클라우드 비용 한도 상향 건의 결재 번호는 F-716 입니다.", "F-716"),
    ("LC11", "2.5k", 56, "late", "물류 창고 자동화 설비의 점검 기준 코드는 W-459 입니다.", "W-459"),
    ("LC12", "2.5k", 56, "late", "연간 라이선스 갱신 계약의 관리 번호는 R-627 입니다.", "R-627"),
    ("LC13", "3.5k", 80, "early", "양자화 회귀 실험에 기록된 기준 시드 코드는 Q-134 입니다.", "Q-134"),
    ("LC14", "3.5k", 80, "early", "백업 테이프 아카이브의 보관 위치 코드는 A-882 입니다.", "A-882"),
    ("LC15", "3.5k", 80, "mid", "장애 복구 리허설에서 사용된 시나리오 번호는 S-547 입니다.", "S-547"),
    ("LC16", "3.5k", 80, "mid", "외부 API 연동 키 교체 일정의 확인 코드는 P-293 입니다.", "P-293"),
    ("LC17", "3.5k", 80, "late", "품질 보증 위원회가 승인한 릴리스 번호는 Z-765 입니다.", "Z-765"),
    ("LC18", "3.5k", 80, "late", "최종 감사 보고서에 첨부된 확인 코드는 N-410 입니다.", "N-410"),
]


def _make_prompt(idx: int, repeats: int, pos_label: str, needle: str) -> str:
    paras = [f"[문단 {k+1}] {FILLERS[(idx * 3 + k) % len(FILLERS)]}" for k in range(repeats)]
    if pos_label == "early":
        insert_at = max(1, int(repeats * 0.12))
    elif pos_label == "mid":
        insert_at = repeats // 2
    else:
        insert_at = max(1, int(repeats * 0.88))
    paras.insert(insert_at, f"[중요 기록] {needle}")
    question = needle.split("는 ")[0].split("가 ")[0].replace("된 ", " ").strip()
    return (
        "아래 장기 운영 기록에서 핵심 코드/번호만 정확히 추출해 한 줄로 답하세요. 다른 설명은 쓰지 마세요.\n\n"
        + "\n".join(paras)
        + f"\n\n질문: 기록에 명시된 '{question}' 값(코드 또는 번호)은 무엇인가요?"
    )


def main() -> None:
    rows = []
    for idx, (pid, tier, repeats, pos_label, needle, expected) in enumerate(CASES):
        rows.append(
            {
                "id": pid,
                "category": "long_ctx",
                "prompt": _make_prompt(idx, repeats, pos_label, needle),
                "expected": expected,
                "meta": {"tier": tier, "needle_pos": pos_label},
            }
        )
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text("\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n", encoding="utf-8")
    print(f"wrote {len(rows)} long-context prompts -> {OUT}")


if __name__ == "__main__":
    main()
