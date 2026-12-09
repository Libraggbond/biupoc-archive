---
title: 'llmnr-disabled: LLMNR Disabled'
cve: ''
severity: 中危
type: ''
vendor: ''
product: llmnrdisabled
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/llmnr-disabled.yaml
biupoc_url: https://poc.biu.life/ti/Je6q9ibUnYcSpQTVjPTAZDdylMIhB7QcKIeBjZ8yWmcMje3LLh1UZGX3BZBD7XBt
references:
- https://www.blackhillsinfosec.com/how-to-disable-llmnr-why-you-want-to/
- https://www.blumira.com/integration/disable-llmnr-netbios-wpad-lm-hash/
- https://projectblack.io/blog/disable-llmnr-gpo-netbios-mdns/
- https://fleetdm.com/queries/link-local-multicast-name-resolution-llmnr-disabled-windows
- https://serverfault.com/questions/952841/verifying-that-llmnr-is-disabled-gpo
- https://blogs.dsu.edu/digforce/2023/08/04/llmnr-nbt-ns-what-it-is-and-how-to-disable-it/
- https://calcomsoftware.com/disable-llmnr-for-network-security/
- https://www.csoonline.com/article/568015/how-to-disable-llmnr-in-windows-server.html
- https://www.reddit.com/r/sysadmin/comments/sbktqr/security_cadence_disable_llmnr/
---

# llmnr-disabled: LLMNR Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Je6q9ibUnYcSpQTVjPTAZDdylMIhB7QcKIeBjZ8yWmcMje3LLh1UZGX3BZBD7XBt) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：llmnrdisabled
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Determine if LLMNR (Link-Local Multicast Name Resolution) is disabled.

## PoC

```yaml
id: llmnr-disabled

info:
  name: LLMNR Disabled
  author: princechaddha
  severity: medium
  description: Determine if LLMNR (Link-Local Multicast Name Resolution) is disabled.
  impact: |
    Enabling LLMNR can expose systems to man-in-the-middle attacks.
  remediation: |
    Disable LLMNR to reduce the risk of such attacks.
  tags: windows,llmnr,network,security,code,windows-audit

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
      $lmnrStatus = Get-ItemProperty -Path 'HKLM:\SOFTWARE\Policies\Microsoft\Windows NT\DNSClient' -Name 'EnableMulticast' -ErrorAction SilentlyContinue
      if ($lmnrStatus -and $lmnrStatus.EnableMulticast -eq 0) {"LLMNR is correctly disabled"} else {"LLMNR is misconfigured or enabled by default"}

    matchers:
      - type: word
        words:
          - "LLMNR is misconfigured or enabled by default"
# digest: 490a0046304402202ef330735a22c55ccf4a6a665d19eec479ffb9ba71949aa3959b90b2ca76927e022049cd69fd3ac665460a3ae89c65979f9a4008bdbe4b8e791985ef6164f8cae195:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_llmnr-disabled-llmnr-disabled.yaml`](../../pocs/2025/2025_llmnr-disabled-llmnr-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/llmnr-disabled.yaml
- https://www.blackhillsinfosec.com/how-to-disable-llmnr-why-you-want-to/
- https://www.blumira.com/integration/disable-llmnr-netbios-wpad-lm-hash/
- https://projectblack.io/blog/disable-llmnr-gpo-netbios-mdns/
- https://fleetdm.com/queries/link-local-multicast-name-resolution-llmnr-disabled-windows
- https://serverfault.com/questions/952841/verifying-that-llmnr-is-disabled-gpo
- https://blogs.dsu.edu/digforce/2023/08/04/llmnr-nbt-ns-what-it-is-and-how-to-disable-it/
- https://calcomsoftware.com/disable-llmnr-for-network-security/
- https://www.csoonline.com/article/568015/how-to-disable-llmnr-in-windows-server.html
- https://www.reddit.com/r/sysadmin/comments/sbktqr/security_cadence_disable_llmnr/
