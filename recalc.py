#!/usr/bin/env python3
"""recalc.py — xlsx 수식을 계산된 값으로 박아넣어 "모든 뷰어"에서 보이게 한다.

문제
----
openpyxl은 워크북을 저장할 때 수식의 캐시 계산값(<v>)을 비운다. 그래서 보고서의
대시보드(KPI·모집현황·합계·매체비교)는 전부 수식이라, Excel처럼 "열 때 재계산"하는
프로그램에서는 보이지만 **Slack 미리보기·구글시트·일부 뷰어에서는 빈칸**으로 보인다.
(BigQuery 일별 원시값만 리터럴이라 그것만 보이는 현상)

해결
----
formulas 라이브러리로 워크북 전체를 계산한 뒤, **openpyxl로 원본을 열어 각 수식셀의
.value만 계산된 리터럴 값으로 치환**한다. 셀 스타일/서식/병합/열폭은 원본 그대로
보존된다(값만 바꾸므로). 결과는 어떤 뷰어에서도 값이 보이는 "스냅샷 보고서".

설계 원칙
  - phase3 엔진(build_final/build_finalresult_bq)은 건드리지 않는다(slack RULE-4).
  - 봇이 build_full 후 업로드 직전에 호출한다. CLI에서도 독립 실행 가능:
        python3 recalc.py <보고서.xlsx>
  - 수식 → 값 치환이므로 결과물의 수식은 정적(스냅샷)이 된다. 라이브 수식이 필요하면
    엔진 원본(보고서_최종/*.xlsx)을 Excel로 열면 된다.
"""
from __future__ import annotations

import os
import re
import sys
import warnings

import openpyxl

# 키 포맷: '[<파일명>]<시트>'!<좌표>  (시트에 공백이 있으면 전체가 따옴표로 감싸짐)
_KEY_RE = re.compile(r"^'?\[(?P<file>[^\]]+)\](?P<sheet>.+?)'?!(?P<coord>[A-Z]+[0-9]+)$")


def _scalar(v):
    """formulas 계산 결과에서 스칼라 값을 추출한다. 배열/넘파이/에러를 정규화."""
    try:
        import numpy as np
    except Exception:
        np = None
    val = v
    if hasattr(val, "value"):  # schedula Ranges 래퍼
        val = val.value
    if np is not None and isinstance(val, np.ndarray):
        if val.size == 0:
            return None
        val = val.ravel()[0]
    if np is not None and isinstance(val, np.generic):
        val = val.item()
    return val


def recalc_to_values(path: str, verbose: bool = False):
    """path xlsx의 수식셀을 계산값으로 치환(in-place). 반환=(path, 치환셀수)."""
    import formulas  # 무거운 import는 호출 시점에만

    warnings.filterwarnings("ignore")

    model = formulas.ExcelModel().loads(path).finish()
    sol = model.calculate()

    fname_u = os.path.basename(path).upper()
    val_map = {}  # (sheet_upper, coord) -> value
    for k, v in sol.items():
        m = _KEY_RE.match(k)
        if not m:
            continue
        if m.group("file").upper() != fname_u:
            continue
        val_map[(m.group("sheet").upper(), m.group("coord"))] = _scalar(v)

    wb = openpyxl.load_workbook(path)  # 스타일/서식 보존 (data_only=False)
    replaced, errors, missing = 0, 0, 0
    for ws in wb.worksheets:
        su = ws.title.upper()
        for row in ws.iter_rows():
            for cell in row:
                if not (isinstance(cell.value, str) and cell.value.startswith("=")):
                    continue
                key = (su, cell.coordinate)
                if key not in val_map:
                    missing += 1
                    continue
                val = val_map[key]
                # Excel 에러(#DIV/0! 등)는 빈칸 처리 (IFERROR로 대부분 이미 ""로 옴)
                if isinstance(val, str) and val.startswith("#"):
                    val = None
                    errors += 1
                cell.value = val
                replaced += 1
    wb.save(path)
    wb.close()
    if verbose:
        print(f"[recalc] 치환 {replaced}셀 / 에러→빈칸 {errors} / 미계산 잔여수식 {missing}")
    return path, replaced


def main(argv=None):
    argv = argv or sys.argv[1:]
    if not argv:
        sys.exit("사용: python3 recalc.py <보고서.xlsx>")
    path = argv[0]
    if not os.path.isfile(path):
        sys.exit(f"[오류] 파일 없음: {path}")
    out, n = recalc_to_values(path, verbose=True)
    print(f"완료: {out} (수식 {n}개 → 값)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
