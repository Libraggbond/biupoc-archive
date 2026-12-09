---
title: 'hyperv-enhanced-session-mode-enabled: Hyper-V Enhanced Session Mode Enabled'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Hyper-V
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/hyperv-enhanced-session-mode-enabled.yaml
biupoc_url: https://poc.biu.life/ti/YVYt3WLwon-SBUVk7kB3sOT-WUVBSpFOtWht22XwvRs1-YczD57qQGl3Dj5s79JzLFqH9ERovKhHHmXLKW2OtLIdLkBb9dpC1hEAF0Y0WLMr
references:
- https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/enhanced-session-mode
- https://www.ninjaone.com/blog/configure-hyper-v-enhanced-session-mode/
- https://www.tenforums.com/virtualization/207328-hyper-v-enhanced-session-mode-not-working-me.html
- https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/use-local-resources-virtual-machine-connection
- https://www.bdrshield.com/blog/hyper-v-enhanced-session-mode/
- https://www.net-usb.com/virtual-usb/hyperv-usb-passthrough/what-is-enhanced-session-mode/
- https://www.elevenforum.com/t/enable-or-disable-hyper-v-enhanced-session-mode-in-windows-11.26314/
- https://www.nakivo.com/blog/install-ubuntu-20-04-on-hyper-v-with-enhanced-session/
- https://www.vinchin.com/vm-tips/enhanced-session-mode.html
- https://www.reddit.com/r/HyperV/comments/14m6909/hyperv_enhanced_session_mode_enabledgreyed_out/
---

# hyperv-enhanced-session-mode-enabled: Hyper-V Enhanced Session Mode Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/YVYt3WLwon-SBUVk7kB3sOT-WUVBSpFOtWht22XwvRs1-YczD57qQGl3Dj5s79JzLFqH9ERovKhHHmXLKW2OtLIdLkBb9dpC1hEAF0Y0WLMr) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Hyper-V
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Determines if Hyper-V Enhanced Session Mode is enabled unnecessarily.

## PoC

```yaml
id: hyperv-enhanced-session-mode-enabled

info:
  name: Hyper-V Enhanced Session Mode Enabled
  author: princechaddha
  severity: medium
  description: Determines if Hyper-V Enhanced Session Mode is enabled unnecessarily.
  impact: |
    Enabling Enhanced Session Mode unnecessarily can expose the virtual machine to additional risks by increasing attack surface.
  remediation: |
    Disable Enhanced Session Mode if not required.
  tags: windows,hyperv,code,windows-audit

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
      $enhancedSession = Get-VMHost | Select-Object -ExpandProperty EnhancedSessionTransportType
      Write-Host "EnhancedSessionMode: $enhancedSession"

    matchers:
      - type: word
        words:
          - "EnhancedSessionMode: VMBus"
# digest: 4b0a00483046022100fb3af596ff992d78bfe7b65da821aeca50b0566a1479e624d0536b109e8fd03f022100862a31a71b72aa0301c931cdbaf9e6c882c18022d5800af7d32a08feea76f81f:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_hyperv-enhanced-session-mode-enabled-hyper-v-enhanced-session-mode-enabled.yaml`](../../pocs/2025/2025_hyperv-enhanced-session-mode-enabled-hyper-v-enhanced-session-mode-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/hyperv-enhanced-session-mode-enabled.yaml
- https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/enhanced-session-mode
- https://www.ninjaone.com/blog/configure-hyper-v-enhanced-session-mode/
- https://www.tenforums.com/virtualization/207328-hyper-v-enhanced-session-mode-not-working-me.html
- https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/use-local-resources-virtual-machine-connection
- https://www.bdrshield.com/blog/hyper-v-enhanced-session-mode/
- https://www.net-usb.com/virtual-usb/hyperv-usb-passthrough/what-is-enhanced-session-mode/
- https://www.elevenforum.com/t/enable-or-disable-hyper-v-enhanced-session-mode-in-windows-11.26314/
- https://www.nakivo.com/blog/install-ubuntu-20-04-on-hyper-v-with-enhanced-session/
- https://www.vinchin.com/vm-tips/enhanced-session-mode.html
- https://www.reddit.com/r/HyperV/comments/14m6909/hyperv_enhanced_session_mode_enabledgreyed_out/
