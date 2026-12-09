---
title: 'windows-defender-realtime-protection-disabled: Windows Defender Real-Time Protection Disabled'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Windows Defender
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/windows-defender-realtime-protection-disabled.yaml
biupoc_url: https://poc.biu.life/ti/uIE86MwsNCZ4IxX10Vui_B220Nasg4Ic5D5MP2gV2W4sG8jQYkJn_jNiuUZK5tsyfzXRmxlzTHaye49dMKD_zfOXwZFdksibpuyRxNdGOChnllSlWRW7lX6Md400xg
references:
- https://learn.microsoft.com/en-us/defender-endpoint/configure-real-time-protection-microsoft-defender-antivirus
- https://www.reddit.com/r/Windows10/comments/1grk4m7/why_is_it_impossible_to_disable_realtime/
- https://learn.microsoft.com/en-us/answers/questions/3850696/windows-defender-real-time-protection-disabled-aft
- https://superuser.com/questions/1757339/how-to-permanently-disable-windows-defender-real-time-protection-with-gpo
- https://serverfault.com/questions/970687/windows-defender-real-time-protection-disabled
- https://www.wisecleaner.com/think-tank/739-Fixed-5-Ways-to-Resolve-Real-Time-Protection-Not-Turning-On-in-Windows-Security.html
- https://detection.fyi/sigmahq/sigma/windows/builtin/windefend/win_defender_real_time_protection_disabled/
- https://www.aomeitech.com/windows-tips/microsoft-defender-real-time-protection-0044.html
- https://www.ninjaone.com/blog/enable-or-disable-real-time-protection-windows/
- https://m.majorgeeks.com/content/page/how_to_turn_on_or_off_windows_defender_real_time_protection.html
---

# windows-defender-realtime-protection-disabled: Windows Defender Real-Time Protection Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/uIE86MwsNCZ4IxX10Vui_B220Nasg4Ic5D5MP2gV2W4sG8jQYkJn_jNiuUZK5tsyfzXRmxlzTHaye49dMKD_zfOXwZFdksibpuyRxNdGOChnllSlWRW7lX6Md400xg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Windows Defender
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if Windows Defender real-time protection is disabled.

## PoC

```yaml
id: windows-defender-realtime-protection-disabled

info:
  name: Windows Defender Real-Time Protection Disabled
  author: princechaddha
  severity: high
  description: Checks if Windows Defender real-time protection is disabled.
  impact: |
    Disabling real-time protection increases the risk of malware infections.
  remediation: |
    Enable Windows Defender real-time protection to secure the system.
  tags: windows,defender,windows-audit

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
      (Get-MpPreference).DisableRealtimeMonitoring

    matchers:
      - type: word
        words:
          - "True"
# digest: 4a0a00473045022100ae62a0f2a22fd5ab361487fd5e83077ac7d183cd5390fae3fa0598ec1a60d30602205959934326eed271719a41c1d444204b97e87088fcee0e39f8629f28dcef7cdc:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_windows-defender-realtime-protection-disabled-windows-defender-real-time-protection-disabl.yaml`](../../pocs/2025/2025_windows-defender-realtime-protection-disabled-windows-defender-real-time-protection-disabl.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/windows-defender-realtime-protection-disabled.yaml
- https://learn.microsoft.com/en-us/defender-endpoint/configure-real-time-protection-microsoft-defender-antivirus
- https://www.reddit.com/r/Windows10/comments/1grk4m7/why_is_it_impossible_to_disable_realtime/
- https://learn.microsoft.com/en-us/answers/questions/3850696/windows-defender-real-time-protection-disabled-aft
- https://superuser.com/questions/1757339/how-to-permanently-disable-windows-defender-real-time-protection-with-gpo
- https://serverfault.com/questions/970687/windows-defender-real-time-protection-disabled
- https://www.wisecleaner.com/think-tank/739-Fixed-5-Ways-to-Resolve-Real-Time-Protection-Not-Turning-On-in-Windows-Security.html
- https://detection.fyi/sigmahq/sigma/windows/builtin/windefend/win_defender_real_time_protection_disabled/
- https://www.aomeitech.com/windows-tips/microsoft-defender-real-time-protection-0044.html
- https://www.ninjaone.com/blog/enable-or-disable-real-time-protection-windows/
- https://m.majorgeeks.com/content/page/how_to_turn_on_or_off_windows_defender_real_time_protection.html
