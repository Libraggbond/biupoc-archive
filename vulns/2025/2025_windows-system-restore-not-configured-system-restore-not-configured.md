---
title: 'windows-system-restore-not-configured: System Restore Not Configured'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: Windows系统还原
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/windows-system-restore-not-configured.yaml
biupoc_url: https://poc.biu.life/ti/krPf2VNSdjli1CR4devjYEauuJdYb6eC1yI5Qbs7u-x-k6zq99i3KUm9HiSSQnEt-U5WdFxOASgRNja13fpV-WZj2Cj5zwKhOxwYkKw
references:
- https://support.microsoft.com/en-us/windows/system-restore-a5ae3ed9-07c4-fd56-45ee-096777ecd14e
- https://www.tenforums.com/backup-restore/179291-system-restore-turn-system-restore-greyed-out.html
- https://www.elevenforum.com/t/system-restore-grayed-out-not-working.6745/
- https://www.groovypost.com/howto/fix-system-restore-not-working-on-windows/
- https://www.webnots.com/3-ways-to-fix-system-restore-greyed-out-in-windows-11/
- https://patrickdomingues.com/2018/11/17/setup-windows-10-system-restore-not-enabled-by-default/
- https://www.drivereasy.com/knowledge/solved-windows-10-system-restore-not-working/
- https://thegeekpage.com/how-to-fix-system-restore-disabled-by-your-system-administrator-or-is-greyed-out-on-windows-11-10/
- https://neosmart.net/wiki/no-system-restore-points/
- https://www.maketecheasier.com/fix-system-restore-not-working-windows/
---

# windows-system-restore-not-configured: System Restore Not Configured

> 数据来源：[BiuPoC](https://poc.biu.life/ti/krPf2VNSdjli1CR4devjYEauuJdYb6eC1yI5Qbs7u-x-k6zq99i3KUm9HiSSQnEt-U5WdFxOASgRNja13fpV-WZj2Cj5zwKhOxwYkKw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Windows系统还原
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if System Restore is not configured, which can prevent recovery from system issues.

## PoC

```yaml
id: windows-system-restore-not-configured

info:
  name: System Restore Not Configured
  author: princechaddha
  severity: medium
  description: Checks if System Restore is not configured, which can prevent recovery from system issues.
  impact: |
    Without System Restore, recovering from system failures may require more drastic measures like reinstallation.
  remediation: |
    Configure System Restore to ensure you can roll back changes if needed.
  tags: windows,code,windows-audit

self-contained: true

code:
  - pre-condition: |
      IsWindows();
    engine:
      - powershell
      - powershell.exe
    args:
      - -ExecutionPolicy
      - Bypass
    pattern: "*.ps1"
    source: |
      $restorePoints = Get-ComputerRestorePoint -ErrorAction SilentlyContinue; if ($null -eq $restorePoints) { Write-Output "SystemRestoreUnavailable" }

    matchers:
      - type: word
        words:
          - "SystemRestoreUnavailable"
# digest: 4b0a00483046022100ef9267888a39da21a4243bc8972c11ab0e4d927192fa0f1a159275a3da6654ae02210092a82b1be5204f7115b00cbfcd0db78a3e3d20b21dfe4484d22a90bb40f61e8d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_windows-system-restore-not-configured-system-restore-not-configured.yaml`](../../pocs/2025/2025_windows-system-restore-not-configured-system-restore-not-configured.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/windows-system-restore-not-configured.yaml
- https://support.microsoft.com/en-us/windows/system-restore-a5ae3ed9-07c4-fd56-45ee-096777ecd14e
- https://www.tenforums.com/backup-restore/179291-system-restore-turn-system-restore-greyed-out.html
- https://www.elevenforum.com/t/system-restore-grayed-out-not-working.6745/
- https://www.groovypost.com/howto/fix-system-restore-not-working-on-windows/
- https://www.webnots.com/3-ways-to-fix-system-restore-greyed-out-in-windows-11/
- https://patrickdomingues.com/2018/11/17/setup-windows-10-system-restore-not-enabled-by-default/
- https://www.drivereasy.com/knowledge/solved-windows-10-system-restore-not-working/
- https://thegeekpage.com/how-to-fix-system-restore-disabled-by-your-system-administrator-or-is-greyed-out-on-windows-11-10/
- https://neosmart.net/wiki/no-system-restore-points/
- https://www.maketecheasier.com/fix-system-restore-not-working-windows/
