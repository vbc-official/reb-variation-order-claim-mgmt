<#
.SYNOPSIS
PowerShell runner for standalone skill repository reb-variation-order-claim-mgmt.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/reb-variation-order-claim-mgmt'
)

$ErrorActionPreference = 'Stop'
$SkillId = '338'
$SkillSlug = 'reb-variation-order-claim-mgmt'
$RepoUrl = 'https://github.com/vbc-official/reb-variation-order-claim-mgmt.git'

$RequiredInputs = @(
    @{ Field = 'Hợp đồng gốc và bảng BOQ'; Detail = 'Hình thức giá hợp đồng (trọn gói hay đơn giá), quy định về ngưỡng phát sinh, thời hạn thông báo sự kiện (Notice of Claim) và quy tắc định giá mới.' },
    @{ Field = 'Tài liệu chứng minh nguồn gốc phát sinh'; Detail = 'Chỉ thị công trường (Site Instruction), bản vẽ thiết kế điều chỉnh, biên bản hiện trường hoặc công văn chậm bàn giao mặt bằng.' },
    @{ Field = 'Tiến độ thi công được duyệt (Baseline Schedule)'; Detail = 'Biểu đồ tiến độ đường găng (MS Project / Primavera P6) đã được Chủ đầu tư/TVGS phê duyệt ban đầu.' },
    @{ Field = 'Báo giá và chứng từ chi phí'; Detail = 'Chiết tính đơn giá mới, báo giá 3 nhà cung cấp (nếu cần), bảng chấm công nhân sự và nhật ký thiết bị trong thời gian bị đình trệ.' }
)
$Checklist = @(
    'Sổ theo dõi Danh mục phát sinh (Variation Order Log / Register).',
    'Mẫu Thông báo phát sinh & Thông báo chậm trễ đúng hạn (Notice Templates).',
    'Hồ sơ đề xuất giá phát sinh (VO Proposal) kèm bảng phân tích đơn giá.',
    'Báo cáo phân tích tác động tiến độ (Time Impact Analysis) đề xuất EOT và Phụ lục hợp đồng.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Quản lý phát sinh khối lượng (Variation Order) và gia hạn tiến độ (EOT)'
            Category = 'Bất động sản, Xây dựng & Đấu thầu'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
