#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="338"
SKILL_SLUG="reb-variation-order-claim-mgmt"
REPO_URL="https://github.com/vbc-official/reb-variation-order-claim-mgmt.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Hợp đồng gốc và bảng BOQ" "Hình thức giá hợp đồng (trọn gói hay đơn giá), quy định về ngưỡng phát sinh, thời hạn thông báo sự kiện (Notice of Claim) và quy tắc định giá mới."
  printf '  - %s: %s\n' "Tài liệu chứng minh nguồn gốc phát sinh" "Chỉ thị công trường (Site Instruction), bản vẽ thiết kế điều chỉnh, biên bản hiện trường hoặc công văn chậm bàn giao mặt bằng."
  printf '  - %s: %s\n' "Tiến độ thi công được duyệt (Baseline Schedule)" "Biểu đồ tiến độ đường găng (MS Project / Primavera P6) đã được Chủ đầu tư/TVGS phê duyệt ban đầu."
  printf '  - %s: %s\n' "Báo giá và chứng từ chi phí" "Chiết tính đơn giá mới, báo giá 3 nhà cung cấp (nếu cần), bảng chấm công nhân sự và nhật ký thiết bị trong thời gian bị đình trệ."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Sổ theo dõi Danh mục phát sinh (Variation Order Log / Register)."
  printf '%s\n' "2. [ ] Mẫu Thông báo phát sinh & Thông báo chậm trễ đúng hạn (Notice Templates)."
  printf '%s\n' "3. [ ] Hồ sơ đề xuất giá phát sinh (VO Proposal) kèm bảng phân tích đơn giá."
  printf '%s\n' "4. [ ] Báo cáo phân tích tác động tiến độ (Time Impact Analysis) đề xuất EOT và Phụ lục hợp đồng."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
