---
title: 'windows-autorun-enabled: AutoRun Enabled'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: windows autorun enabled
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/windows-autorun-enabled.yaml
biupoc_url: https://poc.biu.life/ti/IQ4piEOcnGDVvUBTaHmy02w9nVKwwhfwxLUaJXFX2CQeSc9e-mKp1hI9Aeji3ODgx8wyvsW1BggWMQ
references:
- https://support.languard.gfi.com/article/122655-why-do-i-get-autorun-is-enabled-vulnerability
- https://superuser.com/questions/663647/windows-autorun-enabled-or-not
- https://learn.microsoft.com/en-us/windows/win32/shell/autoplay-reg
- https://basila.medium.com/protect-your-windows-10-from-being-infected-by-dirty-autorun-usb-scripts-permanently-49c4661b831e
- https://en.wikipedia.org/wiki/AutoRun
- https://www.syxsense.com/securityarticles/windows_policies/syx-1016-11400.html
- https://www.manageengine.com/vulnerability-management/misconfiguration/os-security-hardening/how-to-disable-autorun-in-windows-via-group-policy.html
- https://www.paubox.com/blog/how-to-disable-autorun-on-your-computer
- https://www.tenable.com/audits/items/CIS_MS_InTune_for_Windows_11_Level_1_v1.0.0.audit:5d2c4c47e764613aaf3ae33e7813c5bb
- https://www.anoopcnair.com/default-behavior-for-autorun-policy-intune/
---

# windows-autorun-enabled: AutoRun Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/IQ4piEOcnGDVvUBTaHmy02w9nVKwwhfwxLUaJXFX2CQeSc9e-mKp1hI9Aeji3ODgx8wyvsW1BggWMQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：windows autorun enabled
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if AutoRun is enabled for removable media.

## PoC

```yaml
id: windows-autorun-enabled

info:
  name: AutoRun Enabled
  author: princechaddha
  severity: medium
  description: Checks if AutoRun is enabled for removable media.
  impact: |
    Enabling AutoRun for removable media can lead to automatic execution of malicious software.
  remediation: |
    Disable AutoRun to prevent potential malware from running automatically when a device is connected.
  tags: windows,autorun,code,windows-audit

self-contained: true

code:
  - pre-condition: |
      IsWindows();
    engine:
      - powershell.exe
    args:
      - -ExecutionPolicy
      - Bypass
    pattern: "*.ps1"
    source: |
      if ((Get-ItemProperty -Path 'HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\Explorer' -Name 'NoDriveTypeAutoRun' -ErrorAction SilentlyContinue).NoDriveTypeAutoRun -ne '0xFF') { Write-Output 'AutoRun is enabled'; }

    matchers:
      - type: word
        words:
          - "AutoRun is enabled"
# digest: 4a0a00473045022043f59bb21d80f39d706a762ebb25bcd04866074dcc30e67188d6eff277fd47eb022100be9888f60d9f69d6b993829443131083030d1dd5b9d57dc29e79b480b303803b:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_windows-autorun-enabled-autorun-enabled.yaml`](../../pocs/2025/2025_windows-autorun-enabled-autorun-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/windows-autorun-enabled.yaml
- https://support.languard.gfi.com/article/122655-why-do-i-get-autorun-is-enabled-vulnerability
- https://superuser.com/questions/663647/windows-autorun-enabled-or-not
- https://learn.microsoft.com/en-us/windows/win32/shell/autoplay-reg
- https://basila.medium.com/protect-your-windows-10-from-being-infected-by-dirty-autorun-usb-scripts-permanently-49c4661b831e
- https://en.wikipedia.org/wiki/AutoRun
- https://www.syxsense.com/securityarticles/windows_policies/syx-1016-11400.html
- https://www.manageengine.com/vulnerability-management/misconfiguration/os-security-hardening/how-to-disable-autorun-in-windows-via-group-policy.html
- https://www.paubox.com/blog/how-to-disable-autorun-on-your-computer
- https://www.tenable.com/audits/items/CIS_MS_InTune_for_Windows_11_Level_1_v1.0.0.audit:5d2c4c47e764613aaf3ae33e7813c5bb
- https://www.anoopcnair.com/default-behavior-for-autorun-policy-intune/
