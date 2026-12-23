# CGM-Based Hypoglycemia Risk Stratification and Pattern Analysis

**연속혈당측정 시계열에서 평균혈당이 놓치는 저혈당 패턴**

김영민 · 홍익대학교 AIA Lab 학부연구 · Medical AI / Time Series  
[분석 방법](docs/methodology.md) · [결과와 한계](docs/experimental_results.md) · [Python 코드](cgm.py) · [Portfolio](https://youngmin-data-portfolio.dataenginerring22.chatgpt.site/)

평균혈당이 비슷하면 저혈당 부담도 비슷할까? 임상 기록과 연결한 **387명**의 CGM을 분석했다. 비저혈당군과 Level 2군의 평균혈당 차이는 **3.30 mg/dL**였지만, 혈당 변동계수(CV)는 **9.06%p** 차이가 났다.

![세 그룹의 평균혈당과 변동계수 비교](figures/analysis_results.png)

| 포스터 집계 | 비저혈당 | Level 1 | Level 2 |
|---|---:|---:|---:|
| 평균혈당 (mg/dL) | 168.58 | 166.12 | 165.28 |
| 변동계수 (%) | 26.08 | 31.58 | 35.14 |

## 분석 설계

![CGM 분석 과정](figures/research_pipeline.png)

- **표본 구성** — 5분 간격 CGM 3,813,778건(398명)과 임상 기록 999명을 연결해 387명을 분석했다.
- **특징 설계** — 평균과 CV로 혈당의 중심과 변동 폭을, TBR로 저혈당 노출을, 에피소드 시작 시각으로 시간 패턴을 요약했다.
- **위험군 정의** — 70 mg/dL 미만 비율이 4% 이상이거나 54 mg/dL 미만 비율이 1% 이상인 32명을 위험군으로 분류했다. 나머지는 355명이다. 위 표의 세 수준은 이 이진 분류와 구분한다.
- **모델 해석** — 같은 관찰 기간의 TBR로 정의한 라벨을 TBR로 분류하면 정답을 입력에서 알 수 있다. SHAP 결과는 분류 규칙을 점검하는 데만 사용했다.

## 직접 실행하기

Python 3.10 이상, 외부 패키지와 파일 입력 없이 실행할 수 있다.

```bash
python cgm.py
python -m unittest -v
```

두 가상 시계열의 평균은 모두 120 mg/dL이다. 한쪽은 일정하고 다른 쪽은 낮은 값과 높은 값이 반복된다. 출력에서 CV, TBR, 에피소드 수와 위험군 판정이 어떻게 달라지는지 비교할 수 있다.

**데이터 접근** | 위 수치는 연구 발표 자료의 집단 통계다. 예제는 계산 로직만 재현하며 원자료, 개인별 결과, 임상 기록, 원본 노트북을 포함하지 않는다.

## 연구 기여와 발표 자료

학부연구에서 수행한 CGM 전처리, 저혈당 구간 탐지, 환자 단위 특징 생성과 그룹 비교를 중심으로 정리했다. 예제 코드는 해당 분석을 독립적으로 실행할 수 있도록 재구성했다.

- 연구 발표 · *CGM 기반 저혈당 위험군 정의와 패턴 분석*
- 공동 연구 포스터 · 김영민 외 4인, *연속혈당측정 시계열에서 평균 기반 집계의 한계와 변동성 기반 FEATURE의 유용성*

저장소 구성 참고 · [MIT-LCP MIMIC Code](https://github.com/MIT-LCP/mimic-code) · [OpenSAFELY](https://github.com/opensafely/vaccine-eligibility)
