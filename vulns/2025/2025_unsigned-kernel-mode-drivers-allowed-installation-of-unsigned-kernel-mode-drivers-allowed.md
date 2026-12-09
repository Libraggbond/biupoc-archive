---
title: 'unsigned-kernel-mode-drivers-allowed: Installation of Unsigned Kernel-Mode Drivers Allowed'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Unsigned Kernel-Mode Drivers
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/unsigned-kernel-mode-drivers-allowed.yaml
biupoc_url: https://poc.biu.life/ti/u3heRXKSxxmxXaUB1gKpR4JIGTr3EZV6KKATj3tkPR35cf3yA5g6cH4yeS6JVijBFqtczInA0lQ84ffPCYQAhhHVWd0eeOB2JFHw-HQAU4jUaeJDEmkfxshdcUv7oA
references:
- https://learn.microsoft.com/en-us/windows-hardware/drivers/install/installing-an-unsigned-driver-during-development-and-test
- https://www.ultimatewindowssecurity.com/wiki/page.aspx?spid=DevicesUnsigned
- https://nuclei-templates.com/vulnerability/dast/
- https://community.osr.com/t/allowing-unattended-installation-of-unsigned-drivers/22394
- https://www.tenforums.com/tutorials/156602-how-enable-disable-driver-signature-enforcement-windows-10-a.html
- https://support.viewsonic.com/en/support/solutions/articles/33000252416-how-to-install-unsigned-drivers-in-windows-10
- https://github.com/Soju06/kernelLoader
- https://www.welivesecurity.com/2022/01/11/signed-kernel-drivers-unguarded-gateway-windows-core/
---

# unsigned-kernel-mode-drivers-allowed: Installation of Unsigned Kernel-Mode Drivers Allowed

> 数据来源：[BiuPoC](https://poc.biu.life/ti/u3heRXKSxxmxXaUB1gKpR4JIGTr3EZV6KKATj3tkPR35cf3yA5g6cH4yeS6JVijBFqtczInA0lQ84ffPCYQAhhHVWd0eeOB2JFHw-HQAU4jUaeJDEmkfxshdcUv7oA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Unsigned Kernel-Mode Drivers
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if the system allows installation of unsigned kernel-mode drivers, which can be malicious.

## PoC

```yaml
id: unsigned-kernel-mode-drivers-allowed

info:
  name: Installation of Unsigned Kernel-Mode Drivers Allowed
  author: princechaddha
  severity: high
  description: Checks if the system allows installation of unsigned kernel-mode drivers, which can be malicious.
  impact: |
    Unsigned kernel-mode drivers can be malicious and compromise system security.
  remediation: |
    Restrict the installation of unsigned drivers by enforcing driver signature checks.
  tags: drivers,kernel-mode,code,windows-audit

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
      if ((Get-ItemProperty 'HKLM:\SOFTWARE\Policies\Microsoft\Windows\DriverInstall' -Name 'BehaviorOnFailedVerify' -ErrorAction SilentlyContinue).BehaviorOnFailedVerify -eq 0) { Write-Output 'Unsigned driver installation allowed'; }

    matchers:
      - type: word
        words:
          - "Unsigned driver installation allowed"
# digest: 4a0a00473045022100fdc8d6474c5d684196142e2d90e9840dd18ca1a1c7ae9bb31dc39a8c39a0a5ea02207c45135d828d0298c89d45253c831bed0b620a6fa4c4a645066993a45c05591b:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_unsigned-kernel-mode-drivers-allowed-installation-of-unsigned-kernel-mode-drivers-allowed.yaml`](../../pocs/2025/2025_unsigned-kernel-mode-drivers-allowed-installation-of-unsigned-kernel-mode-drivers-allowed.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/unsigned-kernel-mode-drivers-allowed.yaml
- https://learn.microsoft.com/en-us/windows-hardware/drivers/install/installing-an-unsigned-driver-during-development-and-test
- https://www.ultimatewindowssecurity.com/wiki/page.aspx?spid=DevicesUnsigned
- https://nuclei-templates.com/vulnerability/dast/
- https://community.osr.com/t/allowing-unattended-installation-of-unsigned-drivers/22394
- https://www.tenforums.com/tutorials/156602-how-enable-disable-driver-signature-enforcement-windows-10-a.html
- https://support.viewsonic.com/en/support/solutions/articles/33000252416-how-to-install-unsigned-drivers-in-windows-10
- https://github.com/Soju06/kernelLoader
- https://www.welivesecurity.com/2022/01/11/signed-kernel-drivers-unguarded-gateway-windows-core/
