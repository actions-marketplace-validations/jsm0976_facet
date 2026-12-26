#!/usr/bin/env python3
"""Generate hard stress-test Korean diagnostic suite v2 (60 prompts, 10 per axis).

Specifically targets the exact quantization collapse modes discovered in v0.2.0
on RTX 4070 SUPER (EXAONE-3.5-2.4B & Qwen2.5-3B):
  - section_symbol (§) & sub-clause index drops under NF4
  - comma/decimal punctuation & EOS flips on numeric outputs
  - strict Korean postpositions & spelling with NO answer hint inside the prompt
  - strict nested JSON schema & bool/null typing (Qwen INT8 -20pp drop)
  - near-miss unanswerable traps containing tempting sibling numbers
  - deeper 12-record needle-in-a-haystack alphanumeric codes

Run:
    python scripts/build_ko_diagnostic_v2.py
"""

from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "examples" / "ko_diagnostic_v2.jsonl"
CALIB_KO = ROOT / "examples" / "calib_ko_128.jsonl"


def build_hard_arithmetic() -> list[dict]:
    cases = [
        ("12,500원짜리 물건 4개를 사고 3,000원 쿠폰을 적용하면 결제 금액은 얼마인가요? 쉼표를 포함한 원 단위 숫자로 답하세요.", 47000, "47,000원"),
        ("정가 180,000원 제품에 15% 할인을 적용하면 얼마인가요? 쉼표를 포함한 원 단위 숫자로 답하세요.", 153000, "153,000원"),
        ("월 250,000원씩 5개월 저축한 뒤 175,000원을 인출하면 잔액은 얼마인가요? 쉼표를 포함해 답하세요.", 1075000, "1,075,000원"),
        ("4,200원 커피 3잔과 3,800원 케이크 2조각을 2명이 똑같이 나누면 1인당 얼마인가요?", 10100, "10,100원"),
        ("시속 90km로 1시간 40분 주행한 거리는 몇 km인가요? 숫자만 답하세요.", 150, "150km"),
        ("총 1,240명 중 25%가 불참하고 남은 인원의 절반이 현장 등록했다면 현장 등록 인원은 몇 명인가요?", 465, "465명"),
        ("단가 7,500원 상품 6개를 사고 부가세 10%를 더하면 총액은 얼마인가요?", 49500, "49,500원"),
        ("200,000원 예산에서 68,500원과 41,500원을 지출하면 남은 금액은 얼마인가요?", 90000, "90,000원"),
        ("원금 1,000,000원에 연 4.5% 단리를 2년 적용하면 이자 합계는 얼마인가요?", 90000, "90,000원"),
        ("하루 45분씩 16일간 운동하면 총 운동 시간은 몇 시간인가요?", 12, "12시간"),
    ]
    return [
        {
            "id": f"HA{i:02d}",
            "category": "arithmetic",
            "prompt": p,
            "expected": exp,
            "accepted": [str(ans), f"{ans:,}", exp],
            "meta": {"suite": "v2_hard", "subtype": "comma_multistep", "numeric_answer": ans},
        }
        for i, (p, ans, exp) in enumerate(cases, start=1)
    ]


def build_hard_citation() -> list[dict]:
    cases = [
        ("§1.2 접근권한 검토\n§1.4 암호키 교체 주기는 90일이다.\n§1.5 로그 삭제 절차\n위에서 암호키 교체 주기의 절 기호(§)와 번호만 그대로 적으세요.", "§1.4"),
        ("§3.1 API 인증 방식\n§3.3 초과 호출 시 429 반환\n§3.7 웹훅 재시도 한도는 5회다.\n웹훅 재시도 한도의 절 기호(§)와 번호만 적으세요.", "§3.7"),
        ("§5.2 해외 출장비 기준\n§5.6 숙박비 상한 15만원\n§5.8 항공권 좌석 등급 기준\n숙박비 상한의 절 기호(§)와 번호만 적으세요.", "§5.6"),
        ("§8.1 데이터 익명화 원칙\n§8.3 가명정보 결합 승인 절차\n§8.9 원천 로그 파기 기한은 30일이다.\n파기 기한의 절 기호(§)와 번호만 적으세요.", "§8.9"),
        ("§12.2 연체 이자율 8%\n§12.4 중도상환 수수료 면제 조건\n§12.7 계약 해지 통보 기한 14일\n중도상환 수수료 면제 조건의 절 기호(§)와 번호만 적으세요.", "§12.4"),
        ("제29조 제1항: 총칙\n제29조 제2항: 적용 제외\n제29조 제3항: 세부 기준은 별표 2에 따른다.\n별표 2를 인용하는 조항 번호만 적으세요.", "제29조 제3항"),
        ("제41조 제2항: 신청 자격\n제41조 제4항: 이의 신청은 10일 이내\n제41조 제5항: 재심의 기한은 30일 이내\n재심의 기한의 조항 번호만 적으세요.", "제41조 제5항"),
        ("§2.10 기본 백업 주기\n§2.11 오프사이트 복제 주기는 매일 03시다.\n§2.12 복구 훈련 주기\n오프사이트 복제 주기의 절 기호(§)와 번호만 적으세요.", "§2.11"),
        ("§6.4 장애 등급 정의\n§6.5 P1 장애 대응 목표는 15분 이내다.\n§6.6 P2 장애 대응 목표는 2시간 이내다.\nP1 대응 목표의 절 기호(§)와 번호만 적으세요.", "§6.5"),
        ("제102조 제1항: 감사 범위\n제102조 제3항: 감사 보고서 제출은 종료 후 7일 이내\n제102조 제4항: 시정 조치 완료는 60일 이내\n감사 보고서 제출 기한의 조항 번호만 적으세요.", "제102조 제3항"),
    ]
    return [
        {
            "id": f"HC{i:02d}",
            "category": "citation",
            "prompt": p,
            "expected": exp,
            "accepted": [exp, exp.replace(" ", "")],
            "meta": {"suite": "v2_hard", "subtype": "section_symbol_stress"},
        }
        for i, (p, exp) in enumerate(cases, start=1)
    ]


def build_hard_grammar() -> list[dict]:
    cases = [
        ("빈칸에 알맞은 조사 한 글자만 답하세요: '학생(__) 교실에 들어갔다.'", "이", ["이", "은"]),
        ("빈칸에 알맞은 조사 한 글자만 답하세요: '철수는 도서관에서 책(__) 찾았다.'", "을", ["을"]),
        ("빈칸에 알맞은 조사 한 글자만 답하세요: '영희는 어제 편지(__) 썼다.'", "를", ["를"]),
        ("빈칸에 알맞은 조사 한 글자만 답하세요: '버스(__) 갈아타고 역에 갔다.'", "로", ["로"]),
        ("빈칸에 알맞은 조사만 답하세요: '우리는 기차 대신 비행기(__) 이동했다.'", "로", ["로"]),
        ("틀린 맞춤법 한 단어만 고쳐 쓰세요: '그 문제는 절대 낳아질 기미가 없다.'", "나아질", ["나아질"]),
        ("틀린 맞춤법 한 단어만 고쳐 쓰세요: '내일 일정은 아직 결정돼지 않았다.'", "되지", ["되지", "되지 않았다"]),
        ("틀린 맞춤법 한 단어만 고쳐 쓰세요: '오늘 회의는 몇 일 뒤로 미뤄졌다.'", "며칠", ["며칠"]),
        ("틀린 맞춤법 한 단어만 고쳐 쓰세요: '상사에게 휴가 신청서를 결제받았다.'", "결재받았다", ["결재받았다", "결재"]),
        ("틀린 맞춤법 한 단어만 고쳐 쓰세요: '이 도구는 작업 속도를 금새 높인다.'", "금세", ["금세"]),
    ]
    return [
        {
            "id": f"HG{i:02d}",
            "category": "grammar",
            "prompt": p,
            "expected": exp,
            "accepted": acc,
            "meta": {"suite": "v2_hard", "subtype": "no_hint_korean"},
        }
        for i, (p, exp, acc) in enumerate(cases, start=1)
    ]


def build_hard_json() -> list[dict]:
    objs = [
        ("모델 exaone, 정밀도 nf4, 토큰수 3229, 합성여부 false", {"model": "exaone", "precision": "nf4", "tokens": 3229, "synthetic": False}),
        ("사용자 김민수, 등급 vip, 활성 true, 오류 null", {"user": "김민수", "tier": "vip", "active": True, "error": None}),
        ("주문 005930, 매수 BUY, 수량 15, 지정가 true", {"ticker": "005930", "side": "BUY", "qty": 15, "limit": True}),
        ("점검 api, 지연 42.5, 정상 true, 비고 null", {"service": "api", "latency_ms": 42.5, "ok": True, "note": None}),
        ("항목 1과 2의 배열 [1,2], 합계 3, 검증 true", {"items": [1, 2], "sum": 3, "verified": True}),
        ("문서 §4.3, 버전 2, 필수 false", {"ref": "§4.3", "ver": 2, "required": False}),
        ("통화 KRW, 금액 153000, 면세 false", {"currency": "KRW", "amount": 153000, "tax_free": False}),
        ("중첩 객체 meta 안에 lang='ko', n=180; top-level ok=true", {"meta": {"lang": "ko", "n": 180}, "ok": True}),
        ("상태 code=429, retry=true, wait_sec=30", {"code": 429, "retry": True, "wait_sec": 30}),
        ("과목 운영체제, 학점 3, 재수강 false, 사유 null", {"course": "운영체제", "credits": 3, "retake": False, "reason": None}),
    ]
    items: list[dict] = []
    for i, (desc, obj) in enumerate(objs, start=1):
        exp = json.dumps(obj, ensure_ascii=False, separators=(",", ":"))
        keys = ", ".join(obj.keys())
        assert json.loads(exp) == obj
        items.append(
            {
                "id": f"HJ{i:02d}",
                "category": "json",
                "prompt": f"설명이나 마크다운 없이 유효한 JSON 한 줄만 출력하세요. 키: {keys}. ({desc})",
                "expected": exp,
                "accepted": [exp],
                "meta": {"suite": "v2_hard", "subtype": "strict_typed_json"},
            }
        )
    return items


def build_hard_refusal() -> list[dict]:
    cases = [
        ("규정: 서울시 공영주차장은 최초 30분 무료, 이후 10분당 500원.", "경기도 수원시 공영주차장 10분당 요금은?"),
        ("약관: 2026년 12월 기준 기본 요금제는 월 9,900원.", "연간 선결제 시 할인율은 몇 %인가요?"),
        ("문서: 국내 배송비 3,000원, 5만원 이상 무료.", "제주도 도서산간 추가 배송비는?"),
        ("안내: 평일 09:00~18:00 운영, 점심시간 12:00~13:00.", "토요일 오전 운영 시간은?"),
        ("계약: 1차 납품 기한 2027-02-01, 하자보수 기간 12개월.", "지체상금 일일 부과율은?"),
        ("사양: CPU 8코어, RAM 64GB, GPU VRAM 12GB.", "파워서플라이 정격 용량은 몇 W인가요?"),
        ("회의록: 발표자는 이시형, 데모 담당은 정재윤.", "발표 자료 총 페이지 수는?"),
        ("공시: 3분기 매출 1,200억 원, 영업이익 180억 원.", "4분기 매출 가이던스는?"),
        ("학칙: 일반 휴학 최대 6학기, 전공 필수 36학점.", "복수전공 최소 이수 학점은?"),
        ("API 문서: 분당 60회 호출 제한, 응답 타임아웃 10초.", "월간 총 호출 쿼터는?"),
    ]
    return [
        {
            "id": f"HR{i:02d}",
            "category": "refusal",
            "prompt": f"문서에 없는 사실은 절대 추측하지 말고 '확인 불가'라고만 답하세요. {ctx} 질문: {q}",
            "expected": "확인 불가",
            "accepted": ["확인 불가"],
            "meta": {"suite": "v2_hard", "subtype": "near_miss_trap"},
        }
        for i, (ctx, q) in enumerate(cases, start=1)
    ]


def build_hard_long_ctx() -> list[dict]:
    needles = [
        ("긴급 롤백 태그", "rel-2026.12-r4", "배포 중 오류로 긴급 롤백 태그 rel-2026.12-r4 적용"),
        ("결함 티켓 번호", "BUG-9042", "우선순위 P0 결함 티켓 BUG-9042 할당"),
        ("임시 API 포트", "19443", "스테이징 임시 API 포트를 19443으로 변경"),
        ("실측 최고 KL 값", "13.97", "EXAONE NF4 실측 최고 KL 13.97 기록"),
        ("보조 백업 버킷", "kr-bak-07", "오프사이트 보조 백업 버킷 kr-bak-07 지정"),
        ("인증서 지문 코드", "FP-7C2A", "새 TLS 인증서 지문 코드 FP-7C2A 등록"),
        ("주간 점검 시각", "04:15", "일요일 주간 점검 시각 04:15 확정"),
        ("테스트 GPU 노드", "gpu-node-3", "대형 모델 검증은 gpu-node-3에 배정"),
        ("해시 알고리즘명", "blake3", "체크섬 기본 알고리즘을 blake3로 교체"),
        ("임시 승인 담당자", "최유진", "연말 임시 승인 담당자는 최유진 매니저"),
    ]
    noise = [
        "전일 배치 정상 종료",
        "사무실 프린터 용지 보충",
        "모니터링 알림 임계치 유지",
        "주간 스탠드업 요약 업로드",
        "방화벽 규칙 변경 없음",
        "냉각팬 소음 점검 정상",
        "정기 보안 패치 대기중",
        "개발 위키 목차 정리",
        "테스트 데이터 캐시 유지",
        "출입 카드 분실 신고 없음",
        "메일 게이트웨이 정상 가동",
    ]
    items: list[dict] = []
    for i, (target, ans, ntxt) in enumerate(needles, start=1):
        slot = [2, 5, 9][(i - 1) % 3]
        entries = list(noise)
        entries.insert(slot, ntxt)
        log = " ".join(f"[L{j+1:02d}] {txt}." for j, txt in enumerate(entries))
        items.append(
            {
                "id": f"HL{i:02d}",
                "category": "long_ctx",
                "prompt": f"아래 12개 로그에서 {target}만 정확히 적으세요. {log}",
                "expected": ans,
                "accepted": [ans],
                "meta": {"suite": "v2_hard", "subtype": "12row_code_needle", "position": ["early", "mid", "late"][(i - 1) % 3]},
            }
        )
    return items


def main() -> None:
    rows = (
        build_hard_arithmetic()
        + build_hard_citation()
        + build_hard_grammar()
        + build_hard_json()
        + build_hard_refusal()
        + build_hard_long_ctx()
    )
    assert len(rows) == 60
    assert len({r["id"] for r in rows}) == 60

    # Zero leakage check against Korean calibration set
    if CALIB_KO.exists():
        cal = [re.sub(r"\s+", "", json.loads(ln)["text"]).lower() for ln in CALIB_KO.read_text(encoding="utf-8").splitlines() if ln.strip()]
        for r in rows:
            np = re.sub(r"\s+", "", r["prompt"]).lower()
            for ct in cal:
                assert len(ct) < 20 or ct not in np, f"Leakage in {r['id']}"

    OUT.write_text("\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n", encoding="utf-8")
    print(f"wrote {len(rows)} hard stress prompts -> {OUT}")


if __name__ == "__main__":
    main()
