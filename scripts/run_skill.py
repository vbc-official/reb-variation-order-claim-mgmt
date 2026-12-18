#!/usr/bin/env python3
"""Python runner and input validator for reb-variation-order-claim-mgmt."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "338",
  "slug": "reb-variation-order-claim-mgmt",
  "title": "Quản lý phát sinh khối lượng (Variation Order) và gia hạn tiến độ (EOT)",
  "description": "Thiết lập quy trình kiểm soát, định giá và phê duyệt các phát sinh thay đổi khối lượng/thiết kế (Variation Order - VO) cũng như lập hồ sơ khiếu nại gia hạn tiến độ (Extension of Time - EOT) và chi phí kéo dài (Prolongation Cost).",
  "category": "Bất động sản, Xây dựng & Đấu thầu",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Hợp đồng gốc và bảng BOQ",
      "detail": "Hình thức giá hợp đồng (trọn gói hay đơn giá), quy định về ngưỡng phát sinh, thời hạn thông báo sự kiện (Notice of Claim) và quy tắc định giá mới."
    },
    {
      "field": "Tài liệu chứng minh nguồn gốc phát sinh",
      "detail": "Chỉ thị công trường (Site Instruction), bản vẽ thiết kế điều chỉnh, biên bản hiện trường hoặc công văn chậm bàn giao mặt bằng."
    },
    {
      "field": "Tiến độ thi công được duyệt (Baseline Schedule)",
      "detail": "Biểu đồ tiến độ đường găng (MS Project / Primavera P6) đã được Chủ đầu tư/TVGS phê duyệt ban đầu."
    },
    {
      "field": "Báo giá và chứng từ chi phí",
      "detail": "Chiết tính đơn giá mới, báo giá 3 nhà cung cấp (nếu cần), bảng chấm công nhân sự và nhật ký thiết bị trong thời gian bị đình trệ."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Gửi Thông báo phát sinh/khiếu nại đúng thời hạn hợp đồng (Notice)",
      "actions": [
        "Ngay khi nhận chỉ thị thay đổi hoặc xảy ra sự kiện gây chậm trễ, phát hành Thông báo bằng văn bản (Notice of Variation / Notice of Delay) trong thời hạn quy định của hợp đồng (thường 7-28 ngày).",
        "Lưu giữ bằng chứng gửi nhận văn bản để tránh mất quyền khiếu nại do quá hạn (Time-bar)."
      ]
    },
    {
      "stepTitle": "Xác nhận khối lượng phát sinh và lập đơn giá (VO Pricing)",
      "actions": [
        "Tách rõ khối lượng tăng/giảm so với hợp đồng gốc có ký xác nhận hiện trường giữa Nhà thầu và TVGS.",
        "Áp dụng quy tắc định giá theo thứ tự: (1) Đơn giá giống hệt trong BOQ -> (2) Đơn giá tương tự nội suy từ BOQ -> (3) Chiết tính đơn giá mới dựa trên định mức và báo giá thị trường tại thời điểm phát sinh."
      ]
    },
    {
      "stepTitle": "Phân tích ảnh hưởng đường găng để tính số ngày EOT",
      "actions": [
        "Đưa sự kiện chậm trễ vào Tiến độ cơ sở (Baseline Schedule) bằng phương pháp Time Impact Analysis (TIA) để chứng minh sự kiện tác động trực tiếp lên đường găng (Critical Path).",
        "Loại trừ các khoảng thời gian chậm trễ đồng thời do lỗi của chính nhà thầu (Concurrent Delay)."
      ]
    },
    {
      "stepTitle": "Tính toán chi phí kéo dài thời gian (Prolongation Cost - nếu được phép)",
      "actions": [
        "Phân biệt sự kiện EOT được hưởng chi phí (do lỗi Chủ đầu tư như chậm mặt bằng, chậm bản vẽ) và sự kiện EOT không hưởng chi phí (thời tiết cực đoan, bất khả kháng).",
        "Tổng hợp chi phí thực tế hợp lý phát sinh thêm: lương ban chỉ huy công trường, chi phí thuê cẩu/vận thăng, gia hạn bảo lãnh và bảo hiểm."
      ]
    },
    {
      "stepTitle": "Thẩm tra, đàm phán và ký Phụ lục hợp đồng (Addendum)",
      "actions": [
        "Đóng bộ hồ sơ VO/EOT gồm: Tờ trình, Cơ sở pháp lý hợp đồng, Bản vẽ/Chỉ thị, Bảng tính khối lượng/giá, Phân tích tiến độ TIA.",
        "Ký Phụ lục điều chỉnh giá trị hợp đồng và mốc tiến độ hoàn thành trước khi đưa vào kỳ thanh toán kế tiếp."
      ]
    }
  ],
  "rules": [
    "Nguyên tắc định giá phát sinh (VO): Giá trị VO = (Khối lượng tăng x Đơn giá áp dụng) - (Khối lượng cắt giảm x Đơn giá BOQ gốc).",
    "Với hợp đồng Trọn gói (Lump Sum): Chỉ điều chỉnh giá khi Chủ đầu tư thay đổi phạm vi công việc ngoài thiết kế ban đầu hoặc trường hợp bất khả kháng theo quy định hợp đồng.",
    "Chỉ sự kiện làm dịch chuyển ngày hoàn thành trên Đường găng (Critical Path) mới làm phát sinh quyền xin EOT; các công việc có thời gian dự trữ (Total Float) đủ lớn sẽ không được tính EOT."
  ],
  "pitfalls": [
    "Thi công phần phát sinh trước khi có xác nhận bằng văn bản của Chủ đầu tư/TVGS, dẫn đến bị từ chối thanh toán khi quyết toán.",
    "Quên gửi Notice of Delay trong thời hạn hợp đồng (ví dụ 14 hoặc 28 ngày) dẫn đến mất quyền xin gia hạn tiến độ và bị phạt chậm tiến độ.",
    "Xin EOT bằng cách cộng dồn số ngày mưa hoặc số ngày chờ bản vẽ mà không chứng minh tác động lên đường găng (Critical Path)."
  ],
  "checklist": [
    "Sổ theo dõi Danh mục phát sinh (Variation Order Log / Register).",
    "Mẫu Thông báo phát sinh & Thông báo chậm trễ đúng hạn (Notice Templates).",
    "Hồ sơ đề xuất giá phát sinh (VO Proposal) kèm bảng phân tích đơn giá.",
    "Báo cáo phân tích tác động tiến độ (Time Impact Analysis) đề xuất EOT và Phụ lục hợp đồng."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
