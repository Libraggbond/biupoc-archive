---
title: 'device-guard-not-configured: Device Guard Not Configured'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Device Guard
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/device-guard-not-configured.yaml
biupoc_url: https://poc.biu.life/ti/OFlhBtRCqO7NFJM-Rje_B3Bb0DFJ-D7_8i0y1tZcE6ybyiQdYSmAi3SglvTTWdp8_AxppeTRpLMnjXp9eQD__SYwBg
references:
- https://learn.microsoft.com/en-us/windows/security/identity-protection/credential-guard/configure
- https://www.tenforums.com/tutorials/68913-enable-disable-device-guard-windows-10-a.html
- https://www.ninjaone.com/blog/verify-credential-guard-in-windows/
- https://knowledge.broadcom.com/external/article/315385
- https://www.policypak.com/resources/pp-blog/device-guard/
- https://www.wisecleaner.com/think-tank/740-Fix-System-Guard-Enabled-But-Not-Running-on-Windows-11.html
- https://www.youtube.com/watch?v=JznlkCoK2dM
- https://www.youtube.com/watch?v=BxjzM5czC3I
- https://www.dell.com/support/kbdoc/en-us/000178346/windows-10-enterprise-security-credential-guard-and-device-guard
- https://learn.microsoft.com/en-us/answers/questions/3914695/credential-guard-service-not-running-but-enabled
---

# device-guard-not-configured: Device Guard Not Configured

> 数据来源：[BiuPoC](https://poc.biu.life/ti/OFlhBtRCqO7NFJM-Rje_B3Bb0DFJ-D7_8i0y1tZcE6ybyiQdYSmAi3SglvTTWdp8_AxppeTRpLMnjXp9eQD__SYwBg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Device Guard
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Verifies if Device Guard is not configured, reducing protection against unauthorized code execution.

## PoC

```yaml
id: device-guard-not-configured

info:
  name: Device Guard Not Configured
  author: princechaddha
  severity: high
  description: Verifies if Device Guard is not configured, reducing protection against unauthorized code execution.
  impact: |
    Not configuring Device Guard reduces the system's ability to block unauthorized code execution.
  remediation: |
    Configure Device Guard to enhance system protection.
  tags: device-guard,code,windows-audit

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
      Get-CimInstance -ClassName Win32_DeviceGuard -Namespace root\Microsoft\Windows\DeviceGuard

    matchers:
      - type: regex
        regex:
          - 'SecurityServicesConfigured\s+:\s+\{0\}'
          - 'SecurityServicesRunning\s+:\s+\{0\}'
          - 'VirtualizationBasedSecurityStatus\s+:\s+0'
        condition: or
# digest: 4a0a00473045022100ce2db0f0342d94e4784b41a5c81e21121440c87f0292b41699ec54094613f6fb022027574b68b277e0595b502a48ffe6ca767ade5c59acb77c0b3f941d5eb6c83f2e:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_device-guard-not-configured-device-guard-not-configured.yaml`](../../pocs/2025/2025_device-guard-not-configured-device-guard-not-configured.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/device-guard-not-configured.yaml
- https://learn.microsoft.com/en-us/windows/security/identity-protection/credential-guard/configure
- https://www.tenforums.com/tutorials/68913-enable-disable-device-guard-windows-10-a.html
- https://www.ninjaone.com/blog/verify-credential-guard-in-windows/
- https://knowledge.broadcom.com/external/article/315385
- https://www.policypak.com/resources/pp-blog/device-guard/
- https://www.wisecleaner.com/think-tank/740-Fix-System-Guard-Enabled-But-Not-Running-on-Windows-11.html
- https://www.youtube.com/watch?v=JznlkCoK2dM
- https://www.youtube.com/watch?v=BxjzM5czC3I
- https://www.dell.com/support/kbdoc/en-us/000178346/windows-10-enterprise-security-credential-guard-and-device-guard
- https://learn.microsoft.com/en-us/answers/questions/3914695/credential-guard-service-not-running-but-enabled
