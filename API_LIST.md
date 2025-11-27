# 백엔드 API 전체 리스트

> **생성일**: 2025-01-20  
> **API 버전**: 1.0.0  
> **기본 URL**: `http://localhost:8000`

---

## 📋 목차

1. [General APIs](#general-apis)
2. [Analysis Results APIs](#analysis-results-apis)
3. [Analysis Results V2 APIs](#analysis-results-v2-apis)
4. [LLM Analysis V2 APIs](#llm-analysis-v2-apis)
5. [PEG Comparison APIs](#peg-comparison-apis)
6. [KPI Query APIs](#kpi-query-apis)
7. [Statistics APIs](#statistics-apis)
8. [Mahalanobis Analysis APIs](#mahalanobis-analysis-apis)

---

## General APIs

**Prefix**: 없음

| Method | Endpoint | Summary | Description |
|--------|----------|---------|-------------|
| `GET` | `/` | API 루트 | API 기본 정보 및 상태 확인 |
| `GET` | `/health` | 헬스 체크 | 데이터베이스 연결 상태, 성능 지표, 시스템 상태 확인 |
| `GET` | `/api/performance` | 성능 통계 | 메모리 사용량, CPU 사용률, 요청 처리 속도 등 실시간 성능 지표 |
| `GET` | `/api/info` | API 정보 | API 상세 정보와 사용 가능한 엔드포인트 목록 |

---

## Analysis Results APIs

**Prefix**: `/api/analysis/results`  
**Tags**: `["Analysis Results"]`

| Method | Endpoint | Summary | Description |
|--------|----------|---------|-------------|
| `POST` | `/api/analysis/results` | 분석 결과 생성 | 새로운 LLM 분석 결과를 생성합니다 |
| `GET` | `/api/analysis/results` | 분석 결과 목록 조회 | 필터링 및 페이지네이션을 지원하는 분석 결과 목록 조회 |
| `GET` | `/api/analysis/results/{result_id}` | 분석 결과 상세 조회 | 특정 ID의 분석 결과 상세 정보 조회 |
| `PUT` | `/api/analysis/results/{result_id}` | 분석 결과 수정 | 특정 ID의 분석 결과를 수정합니다 |
| `DELETE` | `/api/analysis/results/{result_id}` | 분석 결과 삭제 | 특정 ID의 분석 결과를 삭제합니다 |
| `GET` | `/api/analysis/results/summary` | 분석 결과 요약 | 분석 결과 통계 요약 조회 |
| `GET` | `/api/analysis/optimization/stats` | 데이터 최적화 통계 | 데이터 최적화 관련 통계 정보 |
| `POST` | `/api/analysis/optimization/cleanup` | 최적화 정리 작업 | 데이터 최적화 정리 작업 실행 |
| `GET` | `/api/analysis/cache/stats` | 캐시 통계 | 캐시 시스템 통계 정보 |
| `POST` | `/api/analysis/cache/clear` | 캐시 정리 | 캐시 데이터 정리 |

---

## Analysis Results V2 APIs

**Prefix**: `/api/analysis/results-v2`  
**Tags**: `["Analysis Results V2 (Simplified)"]`

| Method | Endpoint | Summary | Description |
|--------|----------|---------|-------------|
| `POST` | `/api/analysis/results-v2/analyze` | LLM 분석 실행 및 결과 저장 | 요청된 조건으로 MCP 분석을 실행하고 결과를 저장 및 반환 |
| `POST` | `/api/analysis/results-v2/` | 분석 결과 생성 (간소화) | MCP에서 전송한 LLM 분석 결과를 저장합니다 |
| `GET` | `/api/analysis/results-v2/` | 분석 결과 목록 조회 | 필터링 및 페이지네이션을 지원하는 분석 결과 목록 조회 |
| `GET` | `/api/analysis/results-v2/{result_id}` | 분석 결과 상세 조회 | 특정 ID의 분석 결과 상세 정보 조회 |
| `DELETE` | `/api/analysis/results-v2/{result_id}` | 분석 결과 삭제 | 특정 ID의 분석 결과 삭제 |
| `GET` | `/api/analysis/results-v2/stats/summary` | 통계 요약 | 분석 결과 통계 요약 (NE, Cell, swname별 집계) |

---

## LLM Analysis V2 APIs

**Prefix**: 없음  
**Tags**: `["LLM Analysis V2"]`

| Method | Endpoint | Summary | Description |
|--------|----------|---------|-------------|
| `POST` | `/api/analysis/trigger-llm-analysis-v2` | LLM 분석 트리거 (V2) | Dashboard에서 LLM 분석을 트리거하고 MCP를 직접 호출하여 results-v2에 저장 |

---

## PEG Comparison APIs

**Prefix**: `/api/analysis/results`  
**Tags**: `["PEG Comparison Analysis"]`

| Method | Endpoint | Summary | Description |
|--------|----------|---------|-------------|
| `GET` | `/api/analysis/results/{result_id}/peg-comparison` | PEG 비교분석 결과 조회 | 특정 분석 결과에 대한 PEG 비교분석 결과 조회 |
| `GET` | `/api/analysis/results/{result_id}/peg-comparison/status` | PEG 비교분석 상태 조회 | 비동기 PEG 비교분석 작업의 상태 조회 |
| `POST` | `/api/analysis/results/{result_id}/peg-comparison/trigger` | PEG 비교분석 트리거 | 특정 분석 결과에 대한 PEG 비교분석을 비동기로 트리거 |
| `GET` | `/api/analysis/results/{result_id}/peg-comparison/cache` | PEG 비교분석 캐시 조회 | 캐시된 PEG 비교분석 결과 조회 |
| `POST` | `/api/analysis/results/{result_id}/peg-comparison/cache/invalidate` | PEG 비교분석 캐시 무효화 | 특정 분석 결과의 PEG 비교분석 캐시 무효화 |
| `GET` | `/api/analysis/results/{result_id}/peg-comparison/history` | PEG 비교분석 이력 조회 | 특정 분석 결과의 PEG 비교분석 실행 이력 조회 |
| `POST` | `/api/analysis/results/{result_id}/peg-comparison/retry` | PEG 비교분석 재시도 | 실패한 PEG 비교분석 작업 재시도 |

---

## KPI Query APIs

**Prefix**: `/api/kpi`  
**Tags**: `["KPI Query", "Choi Algorithm"]`

| Method | Endpoint | Summary | Description |
|--------|----------|---------|-------------|
| `POST` | `/api/kpi/query` | KPI 데이터 쿼리 (개선된) | 여러 KPI 타입을 동시에 조회하는 개선된 쿼리 엔드포인트 |
| `POST` | `/api/kpi/timeseries` | KPI 시계열 쿼리 | PEG/NE/CellID/시간을 포함한 시계열 데이터 쿼리 |
| `POST` | `/api/kpi/choi-analysis` | Choi 알고리즘 KPI 판정 | Choi 알고리즘을 사용한 3GPP KPI Pegs 판정 |
| `GET` | `/api/kpi/info` | KPI API 정보 | KPI API 상세 정보 |

---

## Statistics APIs

**Prefix**: `/api/statistics`  
**Tags**: `["statistics"]`

| Method | Endpoint | Summary | Description |
|--------|----------|---------|-------------|
| `POST` | `/api/statistics/compare` | 두 기간 KPI 데이터 비교 분석 | 두 개의 날짜 구간에 대한 KPI 데이터 비교 분석 |
| `GET` | `/api/statistics/db` | Statistics 데이터베이스 정보 | Statistics 데이터베이스 연결 정보 조회 |
| `POST` | `/api/statistics/validate` | 데이터 일관성 검증 | 두 기간 데이터의 일관성 검증 |

---

## Mahalanobis Analysis APIs

**Prefix**: `/api/mahalanobis`  
**Tags**: `["Mahalanobis Analysis"]`

| Method | Endpoint | Summary | Description |
|--------|----------|---------|-------------|
| `POST` | `/api/mahalanobis/analyze` | 마할라노비스 거리 분석 | KPI 데이터에 대한 마할라노비스 거리 분석 수행 |
| `POST` | `/api/mahalanobis/batch-analyze` | 배치 마할라노비스 분석 | 여러 KPI 데이터셋에 대한 배치 분석 |
| `GET` | `/api/mahalanobis/result/{result_id}` | 분석 결과 조회 | 특정 분석 결과 ID의 마할라노비스 분석 결과 조회 |
| `GET` | `/api/mahalanobis/results` | 분석 결과 목록 조회 | 마할라노비스 분석 결과 목록 조회 |
| `POST` | `/api/mahalanobis/validate` | 데이터 검증 | 마할라노비스 분석을 위한 입력 데이터 검증 |
| `POST` | `/api/mahalanobis/compare` | 분석 결과 비교 | 두 개의 마할라노비스 분석 결과 비교 |
| `POST` | `/api/mahalanobis/export` | 분석 결과 내보내기 | 마할라노비스 분석 결과를 파일로 내보내기 |
| `POST` | `/api/mahalanobis/import` | 분석 결과 가져오기 | 파일에서 마할라노비스 분석 결과 가져오기 |
| `GET` | `/api/mahalanobis/stats` | 분석 통계 | 마할라노비스 분석 통계 정보 |

---

## 📊 API 통계

- **총 API 개수**: 약 40개
- **라우터 개수**: 8개
- **HTTP 메서드 분포**:
  - `GET`: 약 18개
  - `POST`: 약 18개
  - `PUT`: 약 1개
  - `DELETE`: 약 2개

---

## 📝 참고사항

1. **API 문서**: Swagger UI (`/docs`) 또는 ReDoc (`/redoc`)에서 상세한 API 문서 확인 가능
2. **인증**: 현재 대부분의 API는 인증 없이 접근 가능 (프로덕션 환경에서는 인증 추가 권장)
3. **에러 처리**: 모든 API는 표준화된 에러 응답 형식을 사용
4. **페이지네이션**: 목록 조회 API는 페이지네이션 지원
5. **필터링**: 대부분의 목록 조회 API는 다양한 필터 옵션 제공

---

## 🔗 관련 문서

- [Backend API Reference](./docs/BACKEND_API_REFERENCE.md)
- [KPI API Documentation](./KPI_API.md)
- [PEG Comparison API](./BACKEND_PEG_COMPARISON_API.md)
- [Analysis API V2 Summary](../docs/ANALYSIS_API_V2_SUMMARY.md)

---

**마지막 업데이트**: 2025-01-20
