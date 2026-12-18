import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
