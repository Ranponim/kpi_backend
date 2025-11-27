"""
MCP 통합 유틸리티

MCP (Model Context Protocol) 모듈과의 연동을 처리하는 공통 로직입니다.
3gpp_analysis_mcp 모듈을 직접 import하여 분석을 실행하고 결과를 변환합니다.
"""

import logging
import sys
import os
import uuid
from datetime import datetime
from typing import Dict, Any, Optional

from ..db import get_database

# 로깅 설정
logger = logging.getLogger(__name__)

# MCP 모듈 경로 추가
MCP_PATH = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../3gpp_analysis_mcp"))
if MCP_PATH not in sys.path:
    sys.path.insert(0, MCP_PATH)
    logger.info(f"MCP 경로 추가: {MCP_PATH}")

# MCP 모듈 import
try:
    from analysis_llm.services import AnalysisService, AnalysisServiceError
    from analysis_llm.repositories import PostgreSQLRepository
    from analysis_llm.utils import TimeRangeParser, DataProcessor
    
    MCP_AVAILABLE = True
    logger.info("MCP 모듈 import 성공 (mcp_integration)")
except ImportError as e:
    MCP_AVAILABLE = False
    logger.error(f"MCP 모듈 ImportError: {e}")
    import traceback
    logger.error(f"MCP 모듈 import 상세 오류:\n{traceback.format_exc()}")
    AnalysisService = None
    AnalysisServiceError = None
    PostgreSQLRepository = None
    TimeRangeParser = None
    DataProcessor = None
except Exception as e:
    # ImportError 외의 다른 예외도 처리 (예: pydantic ValidationError, ValueError 등)
    MCP_AVAILABLE = False
    logger.error(f"MCP 모듈 로드 중 예외 발생: {type(e).__name__}: {e}")
    import traceback
    logger.error(f"MCP 모듈 로드 상세 오류:\n{traceback.format_exc()}")
    AnalysisService = None
    AnalysisServiceError = None
    PostgreSQLRepository = None
    TimeRangeParser = None
    DataProcessor = None


async def execute_mcp_analysis(
    db_config: Dict[str, Any],
    request_data: Dict[str, Any],
    analysis_id: Optional[str] = None
) -> Dict[str, Any]:
    """
    MCP AnalysisService를 직접 호출하여 분석 실행
    
    Args:
        db_config: PostgreSQL 연결 정보
        request_data: 분석 요청 데이터
        analysis_id: 분석 ID (없으면 생성)
        
    Returns:
        Dict: V2 형식으로 변환된 분석 결과
    """
    if not MCP_AVAILABLE:
        raise RuntimeError("MCP 모듈을 사용할 수 없습니다.")

    if not analysis_id:
        analysis_id = str(uuid.uuid4())

    try:
        logger.info(f"🔬 MCP 분석 실행 시작: {analysis_id}")
        
        # [1] PostgreSQLRepository 생성
        db_repository = PostgreSQLRepository(
            host=db_config["host"],
            port=db_config["port"],
            user=db_config["user"],
            password=db_config["password"],
            dbname=db_config["dbname"]
        )
        
        # [2] AnalysisService 생성
        analysis_service = AnalysisService(
            database_repository=db_repository,
            time_parser=TimeRangeParser(),
            data_processor=DataProcessor()
        )
        
        # [3] MCP 분석 요청 데이터 구성
        mcp_request = {
            "n_minus_1": request_data.get("n_minus_1"),
            "n": request_data.get("n"),
            "table": db_config.get("table", "summary"),
            "analysis_id": analysis_id,
        }
        
        # [옵션] 컬럼 매핑 오버라이드 (요청에 있는 경우에만 전달)
        if "columns" in request_data:
            mcp_request["columns"] = request_data["columns"]
        
        # filters 추가
        if request_data.get("ne_id") or request_data.get("cell_id"):
            mcp_request["filters"] = {}
            if request_data.get("ne_id"):
                mcp_request["filters"]["ne"] = request_data.get("ne_id")
            if request_data.get("cell_id"):
                mcp_request["filters"]["cellid"] = request_data.get("cell_id")
        
        # [4] MCP 분석 실행
        logger.info("⚡ MCP 분석 실행 중...")
        mcp_result = analysis_service.perform_analysis(mcp_request)
        
        logger.info(f"✅ MCP 분석 완료: {analysis_id}")
        
        # [5] Repository 정리
        db_repository.close()
        
        # [6] V2 형식으로 변환
        v2_payload = convert_mcp_result_to_v2_format(
            mcp_result,
            analysis_id,
            request_data
        )
        
        return v2_payload
        
    except Exception as e:
        logger.exception(f"❌ MCP 분석 실행 중 오류: {analysis_id}, {e}")
        raise


def convert_mcp_result_to_v2_format(
    mcp_result: Dict[str, Any],
    analysis_id: str,
    request_data: Dict[str, Any]
) -> Dict[str, Any]:
    """
    MCP 분석 결과를 V2 API 형식으로 변환
    """
    # MCP 결과 구조 확인
    source_metadata = mcp_result.get("source_metadata", {})
    llm_analysis = mcp_result.get("llm_analysis", {})
    peg_comparisons = mcp_result.get("peg_comparisons", [])
    choi_result = mcp_result.get("choi_result", {})
    
    # 시간 범위 파싱
    analysis_period = {}
    if "time_ranges" in mcp_result:
        time_ranges = mcp_result["time_ranges"]
        n_minus_1 = time_ranges.get("n_minus_1", {})
        n = time_ranges.get("n", {})
        
        analysis_period = {
            "n_minus_1_start": n_minus_1.get("start", ""),
            "n_minus_1_end": n_minus_1.get("end", ""),
            "n_start": n.get("start", ""),
            "n_end": n.get("end", "")
        }
    
    # V2 페이로드 구성
    v2_payload = {
        "analysis_id": analysis_id,
        "ne_id": source_metadata.get("ne_id", request_data.get("ne_id", "All NEs")),
        "cell_id": str(source_metadata.get("cell_id", request_data.get("cell_id", "All cells"))),
        "swname": source_metadata.get("swname", request_data.get("swname", "Unknown")),
        "rel_ver": source_metadata.get("rel_ver"),
        "analysis_period": analysis_period,
        "choi_result": {
            "enabled": bool(choi_result),
            "status": choi_result.get("overall", "unknown") if choi_result else "not_run",
            "score": choi_result.get("score"),
            "reasons": choi_result.get("reasons", [])
        } if choi_result else None,
        "llm_analysis": llm_analysis,
        "peg_comparisons": peg_comparisons,
        "created_at": datetime.utcnow(),
        "metadata": mcp_result.get("metadata", {})
    }
    
    return v2_payload



