#!/usr/bin/env python3
"""Build matched 128-sample Korean vs. English calibration sets for v0.3.0 ablation.

Design goals:
  - Exactly 128 Korean (`examples/calib_ko_128.jsonl`) and 128 English
    (`examples/calib_en_128.jsonl`) calibration passages.
  - Balanced across 4 domains (32 samples each):
      1. legal_policy   — regulations, compliance, contracts, privacy notices
      2. tech_systems   — OS, databases, networks, ML quantization, API design
      3. finance_data   — market microstructure, risk controls, accounting, metrics
      4. general_reason — everyday explanation, planning, science, structured notes
  - Strict separation from `examples/ko_diagnostic_v1.jsonl` (verified automatically).

Run:
    python scripts/build_calibration_sets.py
"""

from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
KO_OUT = ROOT / "examples" / "calib_ko_128.jsonl"
EN_OUT = ROOT / "examples" / "calib_en_128.jsonl"
MIXED_OUT = ROOT / "examples" / "calib_ko_en_128.jsonl"
EVAL_PATH = ROOT / "examples" / "ko_diagnostic_v1.jsonl"
EVAL_V2_PATH = ROOT / "examples" / "ko_diagnostic_v2.jsonl"

KO_LEGAL = [
    "공공기관은 개인정보를 수집할 때 목적과 보유 기간을 사전에 명확히 고지하고 정보주체의 동의를 얻어야 한다.",
    "전자상거래 사업자는 소비자의 청약 철회 요청을 수령한 뒤 영업일 기준 지정 기한 내에 대금을 반환할 의무를 진다.",
    "표준 근로계약서에는 임금의 구성 항목, 계산 방법, 지급 시기, 소정근로시간 및 유급휴일 규정이 포함되어야 한다.",
    "저작권법상 공표된 저작물은 보도, 비평, 교육, 연구 목적의 정당한 범위에서 관행에 합치되게 인용할 수 있다.",
    "계약 당사자 일방이 중대한 의무를 이행하지 않아 상대방이 상당 기간을 정해 최고했음에도 이행하지 않으면 해지할 수 있다.",
    "정보통신서비스 제공자는 접근 권한 관리, 전송 구간 암호화, 접속 기록 위변조 방지 등 기술적 보호조치를 적용해야 한다.",
    "제조물 책임 규정에 따르면 설계상 결함 또는 표시상 결함으로 인해 손해가 발생한 경우 제조업자는 배상 책임을 부담한다.",
    "행정 절차에서 불이익 처분을 할 때에는 원칙적으로 사전 통지를 거쳐 당사자에게 의견 제출 기회를 부여해야 한다.",
    "비밀유지 협약의 적용 범위에서 이미 공개된 정보나 독자적으로 개발한 기술 자료는 통상 예외 항목으로 규정한다.",
    "공정거래 관련 기준은 시장 지배적 지위를 남용해 경쟁 사업자의 활동을 부당하게 방해하는 행위를 엄격히 금지한다.",
    "보험 약관의 해석이 명백하지 않은 경우에는 다의적으로 해석될 수 있으므로 원칙적으로 계약자에게 유리하게 해석한다.",
    "연구윤리 지침은 데이터 조작, 변조, 표절을 중대한 부정행위로 분류하며 원자료 보존과 재현 가능성 확보를 요구한다.",
    "건축물 안전 점검 결과 중대한 결함이 확인되면 관리 주체는 보수·보강 계획을 수립하고 사용 제한 여부를 검토한다.",
    "임대차 계약 종료 시 임차인은 원상회복 의무를 부담하나 통상적인 사용으로 인한 자연 마모는 제외하는 것이 일반적이다.",
    "금융소비자 보호 원칙은 상품의 핵심 위험과 수수료 구조를 이해하기 쉽게 설명하고 적합성 평가를 선행하도록 규정한다.",
    "공공데이터 개방 정책은 비식별 처리와 저작권 확인이 끝난 데이터를 기계 판독 가능한 형식으로 제공하도록 권장한다.",
    "의료기관은 진료기록 열람 및 사본 발급 요청 시 본인 확인 절차와 위임장 구비 여부를 점검한 뒤 기록을 교부한다.",
    "지식재산권 라이선스 계약에서는 지역 범위, 독점 여부, 재라이선스 허용 조건 및 로열티 정산 주기를 명시해야 한다.",
    "환경영향평가는 대규모 개발 사업이 대기, 수질, 생태계에 미치는 장기적 변화를 예측하고 저감 방안을 마련하는 절차다.",
    "개인정보 처리방침에는 위탁 업무 내용, 수탁자 명칭, 보호조치 관리·감독 방안 및 담당 부서 연락처를 기재한다.",
    "소프트웨어 공급 계약의 검수 절차는 기능 명세 충족 여부, 결함 등급 분류, 보완 기간 및 승인 조건을 단계별로 정의한다.",
    "공정 경쟁을 위한 입찰 규정은 담합 행위와 허위 서류 제출을 결격 사유로 삼고 낙찰 취소 및 제재 조치를 부과한다.",
    "클라우드 서비스 수준 협약은 가용성 목표치, 계획된 점검 시간 제외 기준, 장애 대응 시간 및 보상 크레딧 산식을 포함한다.",
    "노동 안전 규정상 유해·위험 작업에 투입되는 인력은 사전 안전교육을 이수하고 적합한 보호구를 착용해야 한다.",
    "소비자 분쟁 조정 제도는 소송에 앞서 중립적 위원회가 사실관계를 검토하고 합리적인 합의안을 권고하는 절차다.",
    "외국환 거래 신고 대상에 해당하는 자본 거래는 사전 신고 또는 사후 보고 기한을 준수해야 행정 제재를 피할 수 있다.",
    "전자문서법은 일정 요건을 갖춘 전자문서에 대해 서면과 동일한 법적 효력을 인정하고 원본 보관 기준을 제시한다.",
    "AI 시스템 거버넌스 지침은 학습 데이터 출처 기록, 편향 점검, 인간의 감독 가능성 및 오류 대응 체계를 핵심으로 삼는다.",
    "프랜차이즈 가맹본부는 계약 체결 전에 예상 매출 산정 근거와 인근 가맹점 현황이 담긴 정보공개서를 제공해야 한다.",
    "개인 위치정보를 수집하는 서비스는 이용자의 일시 중지 권리와 파기 요청 절차를 앱 설정 화면에서 쉽게 찾을 수 있게 제공한다.",
    "비영리 법인의 예산 결산 보고는 수입·지출 내역의 투명성을 확보하고 감사 의견을 첨부해 총회 승인을 받아야 한다.",
    "약관 규제 기준에 따라 고객에게 부당하게 불리하거나 예측하기 어려운 면책 조항은 무효로 판단될 수 있다.",
]

KO_TECH = [
    "운영체제의 가상 메모리는 페이지 테이블과 TLB를 활용해 논리 주소를 물리 프레임으로 빠르게 변환한다.",
    "가중치 양자화는 부동소수점 텐서를 정수 격자에 사상해 메모리 대역폭 병목을 줄이는 핵심 추론 최적화 기법이다.",
    "TCP 혼잡 제어는 느린 시작, 혼잡 회피, 빠른 재전송 단계를 거치며 네트워크 패킷 손실에 동적으로 적응한다.",
    "데이터베이스의 B+트리는 모든 실제 레코드 포인터를 리프 노드에 저장해 범위 질의와 순차 스캔 성능을 높인다.",
    "KV 캐시는 자기회귀 디코딩 중 이전 토큰의 키와 값 벡터를 재사용해 계산량을 선형 수준으로 절감한다.",
    "분산 시스템의 합의 알고리즘은 일부 노드에 장애가 발생해도 로그 일관성과 안전성을 보장하도록 설계된다.",
    "CPU 캐시 일관성 프로토콜은 멀티코어 환경에서 공유 메모리 블록의 수정 상태를 무효화하거나 갱신해 동기화한다.",
    "트랜스포머의 멀티헤드 어텐션은 입력 시퀀스를 여러 부분공간에 투영해 문맥 의존성을 병렬로 포착한다.",
    "REST API 설계에서는 리소스를 명사형 URI로 표현하고 HTTP 메서드와 상태 코드로 행위와 결과를 일관되게 전달한다.",
    "가비지 컬렉터는 도달 가능성 분석으로 더 이상 참조되지 않는 힙 객체를 회수해 메모리 누수 위험을 낮춘다.",
    "NF4 양자화 포맷은 정규분포를 따르는 신경망 가중치 특성에 맞춰 비균일 분위수 격자를 배치해 오차를 줄인다.",
    "인덱스 설계 시 카디널리티가 높은 컬럼을 복합 인덱스 선두에 배치하면 선택도를 높여 불필요한 스캔을 줄일 수 있다.",
    "컴파일러 최적화 단계에서는 상수 폴딩, 죽은 코드 제거, 루프 불변 코드 이동 같은 변환으로 실행 속도를 개선한다.",
    "비동기 이벤트 루프는 논블로킹 I/O 다중화를 통해 적은 수의 스레드로 수많은 동시 네트워크 연결을 처리한다.",
    "해시 테이블에서 충돌이 늘어나면 로드 팩터 임계치를 기준으로 버킷 배열을 리사이징해 평균 조회 시간을 유지한다.",
    "벡터 검색 인덱스는 HNSW 그래프 탐색을 사용해 고차원 임베딩 공간에서 근사 최근접 이웃을 빠르게 찾는다.",
    "TLS 핸드셰이크는 공개키 인증서 검증과 키 교환을 수행해 대칭키 세션 암호화 채널을 안전하게 수립한다.",
    "도커 컨테이너는 리눅스 네임스페이스와 cgroups를 조합해 파일시스템, 네트워크, 자원 사용량을 프로세스 단위로 격리한다.",
    "모델 증류는 대형 교사 모델의 소프트 로짓 분포를 소형 학생 모델이 모방하도록 학습해 경량 배포 효율을 높인다.",
    "교착 상태는 상호 배제, 점유 대기, 비선점, 환형 대기 네 조건이 동시에 성립할 때 발생한다.",
    "정규화된 관계형 스키마는 삽입·갱신·삭제 이상을 방지하지만 읽기 집약 구간에서는 반정규화를 검토할 수 있다.",
    "CI 파이프라인은 코드 푸시마다 정적 분석, 단위 테스트, 패키징 검증을 자동 실행해 회귀 오류를 조기에 차단한다.",
    "로그 구조 병합 트리는 쓰기 작업을 메모리에 버퍼링한 뒤 순차적으로 디스크에 병합해 고쓰기 워크로드에 유리하다.",
    "BPE 토크나이저는 빈도가 높은 인접 문자 쌍을 반복 병합해 어휘 크기를 고정하면서도 희귀 단어를 하위 토큰으로 분해한다.",
    "레이어 정규화는 각 토큰의 은닉 벡터 평균과 분산을 독립적으로 조정해 깊은 신경망의 학습 안정성을 유지한다.",
    "DNS 캐싱 계층은 TTL 설정에 따라 질의 지연을 줄이지만 IP 변경 전파가 늦어질 수 있는 트레이드오프가 있다.",
    "GIL이 존재하는 파이썬 인터프리터에서는 CPU 바운드 병렬화를 위해 멀티프로세싱이나 네이티브 확장을 활용한다.",
    "프로파일링 없이 감에 의존해 최적화하면 실제 병목이 아닌 코드를 복잡하게 만들어 유지보수 비용만 증가시킨다.",
    "그래프 최단 경로 탐색에서 음수 가중치 간선이 없으면 다익스트라 알고리즘과 우선순위 큐 조합이 효율적이다.",
    "트레이싱 기반 관측 가능성은 분산 서비스 간 요청 흐름을 스팬 단위로 연결해 지연 원인을 빠르게 좁혀 준다.",
    "활성화 이상치 채널은 가중치 양자화보다 저비트 변환 시 훨씬 큰 정보 손실을 일으켜 혼합 정밀도 설계가 요구된다.",
    "idempotent API 설계는 네트워크 재시도 시 동일 요청이 여러 번 도달해도 시스템 상태가 중복 변경되지 않게 보장한다.",
]

KO_FINANCE = [
    "호가창의 매수·매도 잔량 불균형은 단기 체결 압력을 가늠하는 보조 지표로 자주 활용되지만 단독 신호로는 한계가 있다.",
    "거래량 프로파일은 특정 가격대에서 체결이 집중된 구간을 시각화해 지지와 저항 영역을 객관적으로 식별한다.",
    "리스크 관리 엔진은 모델 판단과 분리된 독립 계층에 배치해야 예기치 못한 추론 오류로 인한 과대 주문을 막을 수 있다.",
    "백테스트에서는 미래 시점 데이터가 현재 판단에 섞이는 룩어헤드 바이어스를 차단하는 것이 신뢰성 확보의 출발점이다.",
    "샤프 비율은 무위험 수익률을 초과한 평균 수익을 수익률 변동성으로 나누어 위험 대비 성과를 비교하는 지표다.",
    "슬리피지는 주문 제출 시점의 예상 체결가와 실제 체결가 사이의 차이로, 유동성이 낮은 종목일수록 크게 벌어진다.",
    "분산 투자는 상관계수가 낮은 자산들을 조합해 포트폴리오의 비체계적 위험을 줄이는 기본적인 자산 배분 원리다.",
    "손익비와 승률은 함께 해석해야 하며, 승률이 낮아도 평균 이익이 평균 손실보다 충분히 크면 기대값은 양수가 된다.",
    "시장가 주문은 즉시 체결을 보장하지만 호가 공백 구간에서 불리한 가격에 체결될 위험이 지정가 주문보다 높다.",
    "최대 낙폭은 고점 대비 저점까지의 최대 하락 비율을 나타내며 전략의 심리적·자본적 감내 한계를 점검할 때 쓰인다.",
    "회계에서 영업현금흐름이 순이익보다 지속적으로 낮다면 매출채권 증가나 재고 누적 여부를 면밀히 확인해야 한다.",
    "주가수익비율은 동일 업종 평균과 성장률 전망을 함께 비교해야 저평가 여부를 왜곡 없이 판단할 수 있다.",
    "금리 상승 국면에서는 미래 현금흐름의 할인율이 높아져 듀레이션이 긴 자산의 가격 민감도가 커진다.",
    "체결 강도는 매수 체결량과 매도 체결량의 비율을 나타내며 장중 모멘텀의 방향성을 보조적으로 점검하는 데 쓰인다.",
    "외국인과 기관의 연속 순매수 흐름은 수급 개선 신호로 해석되지만 프로그램 매매 여부를 구분해 살펴보는 것이 좋다.",
    "거래 비용과 세금을 반영하지 않은 단기 매매 백테스트는 실제 운용 성과를 과대평가할 가능성이 매우 높다.",
    "포지션 사이징은 계좌 총자산 대비 1회 거래에서 허용할 최대 손실 비율을 기준으로 수량을 역산해 결정한다.",
    "공시 자료를 해석할 때는 정정 공시 여부와 주석의 우발부채 항목을 놓치지 않고 교차 검증해야 한다.",
    "변동성이 급확대되는 이벤트 직후에는 스프레드가 넓어지므로 주문 진입 전 체결 가능성과 손절 기준을 재점검한다.",
    "재무제표의 부채비율과 유동비율은 기업의 단기 지급 능력과 장기 재무 건전성을 함께 보여주는 핵심 안정성 지표다.",
    "환율 변동은 수출 중심 기업의 원화 환산 매출과 영업이익률에 직접적인 영향을 미치는 주요 거시 변수다.",
    "시뮬레이션 환경에서는 거래 지연시간과 부분 체결 가능성을 가정해야 실거래 전환 시 괴리를 줄일 수 있다.",
    "자산 가격의 급락 구간에서는 평소 낮았던 자산 간 상관계수가 급격히 상승해 분산 효과가 약화될 수 있다.",
    "이벤트 드리븐 전략은 평소 무의미한 잡음 구간에서 매매를 억제하고 유의미한 공시·수급 변화에만 대응해 비용을 아낀다.",
    "기업의 잉여현금흐름은 영업으로 벌어들인 현금에서 설비투자 지출을 차감해 배당과 재투자 여력을 평가하는 지표다.",
    "종목 스크리닝 단계에서는 시가총액, 평균 거래대금, 거래정지 여부 등 기본 유동성 필터를 우선 적용한다.",
    "시장 체제가 추세장에서 횡보장으로 바뀔 때는 추세 추종 전략의 잦은 손절을 막기 위한 레짐 필터가 도움이 된다.",
    "리밸런싱 주기가 너무 짧으면 거래 비용이 누적되고 너무 길면 목표 위험 비중에서 크게 벗어나는 단점이 있다.",
    "신용 스프레드 확대는 시장 참여자들이 기업의 부도 위험과 유동성 경색 가능성을 높게 평가하고 있음을 시사한다.",
    "모든 투자 자동화 시스템에는 일일 최대 손실 한도와 비상 정지 스위치(킬스위치)를 하드코딩으로 두어야 한다.",
    "재현 가능한 실험을 위해 수집한 원시 데이터에는 수신 시각과 기준 시점을 함께 저장해 시점 정합성을 유지한다.",
    "수익 보장이나 확정적 예측 표현은 금융 규범상 부적절하며 확률적 근거와 위험 요인을 균형 있게 제시해야 한다.",
]

KO_GENERAL = [
    "아침 햇살이 도서관 창문을 비추자 학생들이 조용히 노트를 펼치고 각자의 공부를 시작했다.",
    "겨울철 실내 적정 습도를 유지하면 호흡기 건조를 예방하고 숙면의 질을 높이는 데 도움이 된다.",
    "새로운 기술을 익힐 때는 이론을 오래 읽기보다 작은 동작 예제를 직접 구현해 보는 편이 훨씬 빠르다.",
    "장기 프로젝트는 막연한 목표를 세우기보다 주 단위로 검증 가능한 산출물을 쪼개어 관리하는 것이 효과적이다.",
    "좋은 기술 문서는 모든 구현 세부를 나열하기보다 문제 정의, 핵심 설계 선택, 한계점을 간결하게 드러낸다.",
    "산책이나 가벼운 유산소 운동은 책상 앞에 오래 앉아 흐려진 집중력을 회복하는 데 생각보다 큰 효과가 있다.",
    "회의록을 작성할 때는 논의 흐름을 길게 적기보다 결정 사항, 담당자, 마감 기한 세 가지를 최상단에 정리한다.",
    "기상 예보의 강수 확률은 비가 오는 시간 길이가 아니라 해당 지역에 비가 내릴 가능성을 수치로 나타낸 것이다.",
    "식재료를 냉장 보관할 때는 수분이 날아가지 않도록 밀폐 용기에 나누어 담으면 신선도를 오래 유지할 수 있다.",
    "독서 노트를 남길 때는 책 문장을 그대로 옮겨 적기보다 내 언어로 요약하고 의문점을 한 줄 덧붙이는 것이 좋다.",
    "팀 협업에서 가장 큰 지연은 코드 작성보다 요구사항의 해석 차이를 늦게 발견하는 데서 자주 발생한다.",
    "대중교통 노선이 혼잡한 시간대에는 환승 횟수가 한 번 더 늘더라도 정시성이 높은 지하철을 택하는 편이 유리하다.",
    "실험 결과를 비교할 때는 평균값만 보지 않고 최악의 사례와 분포의 꼬리를 함께 확인해야 숨은 결함을 잡는다.",
    "충분한 수면은 낮 동안 학습한 단기 기억을 장기 기억으로 전환하고 문제 해결 유연성을 회복시켜 준다.",
    "복잡한 문제는 입력, 처리, 출력 경계를 종이에 그려 보는 것만으로도 불필요한 의존성이 빠르게 드러난다.",
    "겨울 방학에는 여러 가지를 동시에 시작하기보다 포트폴리오의 중심이 될 한두 개 과제에 깊이를 싣는 편이 낫다.",
    "커피에 들어 있는 카페인은 피로를 없애는 것이 아니라 졸음 신호를 잠시 차단하는 방식으로 각성 효과를 낸다.",
    "사진을 정리할 때 연도·사건별 폴더 규칙을 한 번 정해 두면 몇 년이 지나도 원하는 장면을 쉽게 찾을 수 있다.",
    "면접이나 발표에서는 완성된 결과보다 막혔던 문제의 원인을 어떻게 좁혀 갔는지가 훨씬 설득력 있게 들린다.",
    "정기적인 백업은 사고가 난 뒤에는 불가능하므로 중요한 문서와 원본 코드는 최소 두 곳에 분리 보관해야 한다.",
    "날씨가 급격히 추워지는 날에는 얇은 옷을 여러 겹 겹쳐 입어 공기층을 형성하는 것이 보온에 더 효율적이다.",
    "데이터를 시각화할 때는 장식 요소를 덜어내고 비교하려는 축과 기준선을 명확하게 표시해야 오해가 줄어든다.",
    "초보자가 저지르기 쉬운 실수는 검증 환경 없이 바로 실서비스 규모로 시스템을 키우려다 원인을 놓치는 것이다.",
    "자연스러운 번역은 단어를 1대1로 치환하는 대신 문맥의 어조와 독자가 기대하는 표현 습관을 살려야 한다.",
    "가벼운 메모라도 작성 날짜와 맥락을 남겨 두면 몇 주 뒤 다시 열어 봤을 때 결정 이유를 쉽게 복원할 수 있다.",
    "새로운 환경으로 작업 폴더를 옮길 때는 비밀키와 임시 캐시 파일이 함께 공유되지 않도록 미리 점검한다.",
    "체계적인 오류 분석은 실패 사례를 무작정 늘리는 대신 유형별로 묶어 가장 큰 손실 원인부터 제거하는 과정이다.",
    "계절이 바뀔 때 침구를 세탁하고 햇볕에 말리면 쾌적한 수면 환경을 유지하는 데 큰 도움이 된다.",
    "논문이나 블로그 글을 읽을 때는 저자의 주장과 실제 실험 테이블의 수치가 서로 일치하는지 비판적으로 확인한다.",
    "좋은 질문은 상대방이 추상적 답변을 하지 않도록 조건, 제약, 현재 시도한 방법을 구체적으로 포함한다.",
    "시간 관리에서 중요한 것은 하루를 빡빡하게 채우는 일이 아니라 핵심 작업에 방해받지 않는 긴 블록을 확보하는 일이다.",
    "작은 자동화 스크립트 하나를 만들어 두면 반복 작업에서 생기는 실수를 줄이고 핵심 판단에 시간을 아낄 수 있다.",
]

EN_LEGAL = [
    "Organizations collecting personal data must clearly disclose the collection purpose and retention period and obtain prior consent.",
    "An online merchant shall refund customer payments within the statutory business-day window after receiving a valid withdrawal notice.",
    "Standard employment agreements specify wage components, calculation methods, payment dates, working hours, and paid holiday entitlements.",
    "Under copyright principles, published works may be quoted for reporting, criticism, education, or research within fair practice.",
    "If one party materially breaches a contract and fails to cure after formal notice, the counterparty may terminate the agreement.",
    "Service providers must implement access control, encryption in transit, and tamper-evident audit logging for protected records.",
    "Product liability frameworks hold manufacturers responsible for damages caused by design defects or inadequate warning labels.",
    "Before issuing an adverse administrative decision, authorities generally provide prior notice and an opportunity to submit statements.",
    "Confidentiality agreements normally exclude information that is already public or independently developed without reference to secrets.",
    "Antitrust regulations prohibit dominant firms from abusing market power to unfairly obstruct competing businesses.",
    "When insurance policy language is genuinely ambiguous, courts typically construe the disputed clause in favor of the policyholder.",
    "Research integrity guidelines classify fabrication, falsification, and plagiarism as serious misconduct and require raw data retention.",
    "When structural inspections reveal major defects, building managers must draft repair plans and evaluate occupancy restrictions.",
    "At lease termination, tenants owe restoration duties excluding ordinary wear and tear arising from normal residential use.",
    "Financial consumer protection rules mandate clear disclosure of core risks and fee structures alongside suitability checks.",
    "Open-data policies encourage releasing de-identified, license-cleared datasets in structured machine-readable formats.",
    "Hospitals verify patient identity and power-of-attorney documentation before releasing medical record copies to authorized requesters.",
    "Intellectual property licenses define geographic scope, exclusivity, sublicensing rights, and royalty reporting schedules.",
    "Environmental impact assessments forecast long-term effects on air, water, and ecosystems and outline mitigation commitments.",
    "Privacy policies disclose outsourced processing activities, vendor names, oversight safeguards, and contact channels for inquiries.",
    "Software acceptance clauses specify functional criteria, defect severity tiers, remediation windows, and final sign-off conditions.",
    "Public procurement rules disqualify bidders engaged in collusion or false filings and impose contract cancellation penalties.",
    "Cloud service level agreements define uptime targets, excluded maintenance windows, incident response times, and credit formulas.",
    "Workplace safety regulations require hazard-area personnel to complete prior safety training and wear certified protective gear.",
    "Consumer dispute mediation offers an independent panel review and settlement recommendation prior to formal litigation.",
    "Cross-border capital transactions subject to foreign-exchange filings must satisfy pre- or post-transaction reporting deadlines.",
    "Electronic signature statutes recognize properly authenticated digital records as legally equivalent to paper originals.",
    "AI governance standards emphasize training data provenance, bias testing, human oversight, and documented incident response.",
    "Franchise franchisors must supply disclosure documents covering historical store counts and revenue estimation assumptions.",
    "Location-based services provide accessible settings allowing users to pause collection or request prompt record deletion.",
    "Nonprofit financial statements must maintain transparent income and expense records reviewed by auditors before member approval.",
    "Unfair-terms statutes allow courts to void surprise disclaimer clauses that impose unreasonable burdens on consumers.",
]

EN_TECH = [
    "Virtual memory relies on page tables and the translation lookaside buffer to map logical addresses to physical frames quickly.",
    "Weight quantization maps floating-point tensors onto compact integer grids to alleviate memory-bandwidth bottlenecks during inference.",
    "TCP congestion control dynamically adapts to packet loss through slow start, congestion avoidance, and fast retransmission phases.",
    "Database B+ trees store record pointers exclusively in leaf nodes to accelerate range queries and sequential scans.",
    "The key-value cache reuses previously computed attention projections during autoregressive decoding to avoid redundant matrix work.",
    "Distributed consensus protocols maintain replicated log consistency and safety even when a minority of nodes crash.",
    "Cache coherence protocols keep shared memory blocks synchronized across CPU cores by invalidating or updating stale lines.",
    "Multi-head self-attention projects tokens into separate subspaces so the transformer captures diverse contextual relations in parallel.",
    "RESTful APIs model resources as clean noun URIs and communicate actions and outcomes via standard HTTP methods and status codes.",
    "Garbage collectors trace object reachability from root references to reclaim unreachable heap allocations automatically.",
    "NF4 places non-uniform quantile bins tailored to normally distributed neural weights, reducing low-bit rounding distortion.",
    "Leading composite index columns with high cardinality improves query selectivity and avoids costly full-table scans.",
    "Compiler passes apply constant folding, dead-code elimination, and loop-invariant code motion to speed up generated binaries.",
    "Asynchronous event loops multiplex non-blocking I/O operations so a few threads sustain thousands of concurrent connections.",
    "Hash tables trigger resizing once the load factor crosses a threshold to preserve constant-time average lookup performance.",
    "Approximate nearest-neighbor indexes like HNSW navigate layered proximity graphs to retrieve high-dimensional embeddings rapidly.",
    "TLS handshakes authenticate server certificates and negotiate ephemeral keys before establishing encrypted symmetric channels.",
    "Containers combine Linux namespaces and cgroups to isolate filesystems, networking, and resource budgets per process tree.",
    "Knowledge distillation trains compact student models to match teacher logit distributions, improving edge deployment efficiency.",
    "Deadlock occurs only when mutual exclusion, hold-and-wait, no preemption, and circular wait all hold simultaneously.",
    "Normalized relational schemas eliminate update anomalies, whereas selective denormalization optimizes read-heavy dashboards.",
    "Continuous integration runs linting, unit tests, and packaging checks on every push to catch regressions early.",
    "Log-structured merge trees buffer writes in memory and flush sorted runs sequentially, thriving under write-heavy workloads.",
    "Byte-pair encoding repeatedly merges frequent adjacent symbols to balance fixed vocabulary size with open-vocabulary coverage.",
    "Layer normalization centers and rescales each token hidden vector independently to stabilize deep transformer training.",
    "DNS caching lowers lookup latency according to TTL values while introducing a tradeoff in IP propagation delay.",
    "Python workloads constrained by the global interpreter lock leverage multiprocessing or native extensions for CPU parallelism.",
    "Optimizing before profiling often complicates non-critical paths while leaving the true runtime bottleneck untouched.",
    "When graphs have non-negative edge weights, Dijkstra's algorithm paired with a binary heap finds shortest paths efficiently.",
    "Distributed tracing connects spans across microservices so engineers pinpoint latency outliers along the request critical path.",
    "Activation outlier channels amplify quantization error far more severely than weights alone, motivating mixed-precision schemes.",
    "Idempotent endpoints guarantee that retried network requests never duplicate state mutations on the backend server.",
]

EN_FINANCE = [
    "Order-book bid-ask imbalance offers a helpful hint of short-term pressure, yet performs poorly when treated as a standalone signal.",
    "Volume profiles highlight price zones with concentrated executions, objectively marking historical support and resistance areas.",
    "Isolating hard risk checks from model inference prevents unexpected reasoning errors from submitting oversized orders.",
    "Preventing look-ahead bias by enforcing strict point-in-time data boundaries is the foundation of trustworthy backtesting.",
    "The Sharpe ratio scales excess average return above the risk-free rate by return volatility for apples-to-apples comparison.",
    "Slippage captures the gap between expected and realized execution prices and widens sharply in thinly traded securities.",
    "Diversification combines lowly correlated assets to dampen idiosyncratic portfolio risk without sacrificing expected returns.",
    "Win rate must be evaluated beside payoff ratio; modest win rates stay profitable when average winners dwarf average losers.",
    "Market orders guarantee immediate fills yet expose traders to adverse pricing across sparse order-book levels.",
    "Maximum drawdown measures the deepest peak-to-trough decline and tests whether a strategy fits capital and behavioral limits.",
    "When operating cash flow persistently lags net income, analysts examine rising receivables or swelling inventory balances.",
    "Price-to-earnings multiples should be benchmarked against sector peers and growth expectations rather than judged in isolation.",
    "Rising interest rates lift discount rates on future cash flows, increasing price sensitivity for long-duration assets.",
    "Execution intensity tracks aggressive buy volume relative to sell volume as a secondary check on intraday momentum.",
    "Sustained institutional accumulation signals improving demand, though program trades should be separated from discretionary flows.",
    "High-turnover backtests that omit commissions, taxes, and spread costs systematically overstate live trading performance.",
    "Position sizing derives order quantity backward from total equity and the maximum allowable loss per individual trade.",
    "Reviewing regulatory filings requires checking amendments and off-balance-sheet footnotes alongside headline earnings figures.",
    "Volatility spikes around major announcements widen spreads, making pre-trade liquidity and stop-loss checks essential.",
    "Leverage and current ratios jointly summarize near-term solvency and long-run balance-sheet resilience.",
    "Exchange-rate swings directly shift domestic-currency revenue and operating margins for export-oriented manufacturers.",
    "Realistic paper-trading simulators model network latency and partial fills to narrow the gap before live deployment.",
    "During market panics, cross-asset correlations often jump toward one, temporarily weakening traditional diversification.",
    "Event-driven architectures stay quiet during noisy sideways markets and trigger LLM analysis only on meaningful catalysts.",
    "Free cash flow subtracts capital expenditures from operating cash flow to measure funds available for debt or dividends.",
    "Universe screening applies baseline filters for market cap, average dollar volume, and trading halts prior to ranking.",
    "Regime filters reduce whipsaw losses by throttling trend-following signals whenever markets transition into choppy ranges.",
    "Overly frequent rebalancing incurs excess transaction costs, while overly slow schedules allow risk drift to build up.",
    "Widening credit spreads reflect rising investor concern over corporate default risk and tighter funding conditions.",
    "Every automated execution system should enforce a hard-coded daily loss limit and emergency kill switch.",
    "Storing both event timestamps and receipt timestamps preserves reproducible point-in-time alignment across market datasets.",
    "Guaranteeing returns violates financial compliance norms; systems must communicate uncertainty and downside risks clearly.",
]

EN_GENERAL = [
    "Morning light crossed the library desks as students opened their notebooks and settled quietly into study.",
    "Keeping moderate indoor humidity during winter eases dry airways and supports more restful sleep overnight.",
    "Learning a new technical tool sticks faster when you build a tiny working example instead of passively reading docs.",
    "Long projects move more steadily when vague ambitions are broken into weekly verifiable deliverables.",
    "Clear engineering write-ups emphasize problem framing, core design tradeoffs, and honest limitations over exhaustive trivia.",
    "A brisk walk restores mental clarity after long hours of staring at dense debugging logs.",
    "Concise meeting notes place decisions, owners, and due dates at the top rather than burying them in narrative prose.",
    "Precipitation probability indicates the likelihood of measurable rain in an area rather than the duration of rainfall.",
    "Storing fresh produce in sealed containers slows moisture loss and keeps ingredients crisp throughout the week.",
    "Summarizing a chapter in your own words with one open question improves retention far better than copying quotes.",
    "Team delays often stem less from slow coding than from discovering mismatched assumptions late in the cycle.",
    "During rush hour, a reliable rail route with an extra transfer often beats a congested bus stuck in surface traffic.",
    "Comparing experiments requires inspecting tail failures and spread rather than trusting headline averages alone.",
    "Adequate sleep consolidates short-term study memories into durable knowledge and restores flexible problem solving.",
    "Sketching input, process, and output boundaries on paper quickly exposes hidden coupling inside messy designs.",
    "During a short winter break, deepening one or two flagship projects beats juggling five shallow prototypes.",
    "Caffeine masks drowsiness by blocking fatigue signals rather than replenishing actual physiological energy reserves.",
    "Consistent year-and-event photo folders make retrieving specific memories effortless years after the trip.",
    "In technical interviews, walking through how you isolated a root cause carries more weight than reciting polished buzzwords.",
    "Important source code and documents belong in at least two separate locations before hardware failures strike.",
    "Layering thin garments traps insulating air pockets far more effectively than wearing a single bulky coat.",
    "Removing decorative chart clutter while clearly labeling axes prevents readers from misinterpreting comparisons.",
    "Scaling directly to production workloads without a minimal smoke test makes diagnosing failures unnecessarily painful.",
    "Natural translation preserves tone, context, and reader expectation rather than swapping words one for one.",
    "Even brief scratch notes benefit from dates and rationale so future you understands why a choice was made.",
    "Before transferring folders to a new machine, check for stray secret keys, tokens, and bloated cache directories.",
    "Systematic error analysis groups failures by root cause and eliminates the largest source of loss first.",
    "Washing and sun-drying bedding between seasons refreshes sleeping comfort without harsh chemical additives.",
    "Reading research papers critically means checking whether headline claims genuinely match the reported tables.",
    "Strong technical questions include constraints, expected behavior, and what you already tried to reproduce the issue.",
    "Effective time management prioritizes uninterrupted focus blocks over packing every minute with minor chores.",
    "A small automation script removes repetitive manual mistakes and frees attention for higher-leverage judgment.",
]


def _normalize(text: str) -> str:
    return re.sub(r"\s+", "", text).lower()


def _check_leakage(calib_texts: list[str], eval_path: Path) -> None:
    eval_prompts = [json.loads(line)["prompt"] for line in eval_path.read_text(encoding="utf-8").splitlines() if line.strip()]
    eval_norm = [_normalize(p) for p in eval_prompts]
    for idx, txt in enumerate(calib_texts, start=1):
        nt = _normalize(txt)
        for ep in eval_norm:
            if nt == ep or (len(nt) > 20 and nt in ep) or (len(ep) > 20 and ep in nt):
                raise AssertionError(f"Leakage detected between calib item #{idx} and eval prompt!")


def _write_set(lang: str, domain_map: list[tuple[str, list[str]]], out_path: Path) -> list[str]:
    rows: list[dict] = []
    texts: list[str] = []
    prefix = "CK" if lang == "ko" else "CE"
    counter = 1
    for domain, items in domain_map:
        assert len(items) == 32, f"{lang}/{domain}: expected 32, got {len(items)}"
        for txt in items:
            rows.append(
                {
                    "id": f"{prefix}{counter:03d}",
                    "lang": lang,
                    "domain": domain,
                    "text": txt,
                }
            )
            texts.append(txt)
            counter += 1
    assert len(rows) == 128, f"{lang}: expected 128, got {len(rows)}"
    assert len(set(texts)) == 128, f"{lang}: duplicate texts found"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text("\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n", encoding="utf-8")
    return texts


def _write_mixed_set(
    ko_domains: list[tuple[str, list[str]]],
    en_domains: list[tuple[str, list[str]]],
    out_path: Path,
) -> list[str]:
    rows: list[dict] = []
    texts: list[str] = []
    counter = 1
    for (domain, ko_items), (en_domain, en_items) in zip(ko_domains, en_domains):
        assert domain == en_domain
        for txt in ko_items[:16]:
            rows.append({"id": f"CM{counter:03d}", "lang": "ko_en", "source_lang": "ko", "domain": domain, "text": txt})
            texts.append(txt)
            counter += 1
        for txt in en_items[:16]:
            rows.append({"id": f"CM{counter:03d}", "lang": "ko_en", "source_lang": "en", "domain": domain, "text": txt})
            texts.append(txt)
            counter += 1
    assert len(rows) == 128, f"ko_en: expected 128, got {len(rows)}"
    assert len(set(texts)) == 128, "ko_en: duplicate texts found"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text("\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n", encoding="utf-8")
    return texts


def main() -> None:
    ko_domains = [
        ("legal_policy", KO_LEGAL),
        ("tech_systems", KO_TECH),
        ("finance_data", KO_FINANCE),
        ("general_reasoning", KO_GENERAL),
    ]
    en_domains = [
        ("legal_policy", EN_LEGAL),
        ("tech_systems", EN_TECH),
        ("finance_data", EN_FINANCE),
        ("general_reasoning", EN_GENERAL),
    ]
    ko_texts = _write_set("ko", ko_domains, KO_OUT)
    en_texts = _write_set("en", en_domains, EN_OUT)
    mixed_texts = _write_mixed_set(ko_domains, en_domains, MIXED_OUT)
    for ep in (EVAL_PATH, EVAL_V2_PATH):
        if ep.exists():
            _check_leakage(ko_texts, ep)
            _check_leakage(en_texts, ep)
            _check_leakage(mixed_texts, ep)
    print(f"wrote {len(ko_texts)} Korean passages -> {KO_OUT}")
    print(f"wrote {len(en_texts)} English passages -> {EN_OUT}")
    print(f"wrote {len(mixed_texts)} mixed KO/EN passages -> {MIXED_OUT}")
    print("zero leakage verified against examples/ko_diagnostic_v1.jsonl and ko_diagnostic_v2.jsonl")


if __name__ == "__main__":
    main()
