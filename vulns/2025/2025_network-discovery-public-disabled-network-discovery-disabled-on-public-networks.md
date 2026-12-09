---
title: 'network-discovery-public-disabled: Network Discovery Disabled on Public Networks'
cve: ''
severity: 中危
type: ''
vendor: ''
product: network-discovery-public-disabled
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/network-discovery-public-enabled.yaml
biupoc_url: https://poc.biu.life/ti/ByvRdVf8B_IbFdcoMQCkK7GQpXhURbnqHdP2K5Ll7XncODRs7xNHmgpN_9ohEoR3p3gNigCrnZ0mmODbQ2vn2EOm5g4fl5IXNUnSwUM
references:
- https://learn.microsoft.com/en-us/troubleshoot/windows-client/networking/cannot-turn-on-network-discovery
- https://superuser.com/questions/1297742/cannot-turn-on-network-discovery-on-win-10
- https://www.elevenforum.com/t/turn-on-or-off-network-discovery-in-windows-11.4578/
- https://nuclei-templates.com/vulnerability/dast/
- https://pattersonsupport.custhelp.com/app/answers/detail/a_id/19189/~/enabling-network-discovery-in-windows
- https://www.asus.com/us/support/faq/1049382/
- https://winaero.com/network-discovery-windows-10/
---

# network-discovery-public-disabled: Network Discovery Disabled on Public Networks

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ByvRdVf8B_IbFdcoMQCkK7GQpXhURbnqHdP2K5Ll7XncODRs7xNHmgpN_9ohEoR3p3gNigCrnZ0mmODbQ2vn2EOm5g4fl5IXNUnSwUM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：network-discovery-public-disabled
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if network discovery is disabled on all public networks.

## PoC

```yaml
id: network-discovery-public-disabled

info:
  name: Network Discovery Disabled on Public Networks
  author: princechaddha
  severity: medium
  description: Checks if network discovery is disabled on all public networks.
  impact: |
    Disabling network discovery on public networks reduces the system's visibility and minimizes the attack surface, preventing potential unauthorized access.
  remediation: |
    Ensure network discovery remains disabled on public networks to maintain secure network configurations.
  tags: network,code,windows-audit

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
      if (-not (Get-NetConnectionProfile | Where-Object { $_.NetworkCategory -eq 'Public' -and $_.NetworkDiscovery -eq 'Discoverable' })) { "Network Discovery is disabled on all Public networks" }

    matchers:
      - type: word
        words:
          - "Network Discovery is disabled on all Public networks"
# digest: 4b0a00483046022100c8f8692f4b032c3f72047cfa5a5e68ada55d8bf4f3def3a630ffecec9fd52cda022100a8daa946988b856f48378a9b8730a69ade02a20fec204011fa4b52ee8494d94d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_network-discovery-public-disabled-network-discovery-disabled-on-public-networks.yaml`](../../pocs/2025/2025_network-discovery-public-disabled-network-discovery-disabled-on-public-networks.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/network-discovery-public-enabled.yaml
- https://learn.microsoft.com/en-us/troubleshoot/windows-client/networking/cannot-turn-on-network-discovery
- https://superuser.com/questions/1297742/cannot-turn-on-network-discovery-on-win-10
- https://www.elevenforum.com/t/turn-on-or-off-network-discovery-in-windows-11.4578/
- https://nuclei-templates.com/vulnerability/dast/
- https://pattersonsupport.custhelp.com/app/answers/detail/a_id/19189/~/enabling-network-discovery-in-windows
- https://www.asus.com/us/support/faq/1049382/
- https://winaero.com/network-discovery-windows-10/
