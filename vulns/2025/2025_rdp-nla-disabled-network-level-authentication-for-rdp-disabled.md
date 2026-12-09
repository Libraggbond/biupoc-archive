---
title: 'rdp-nla-disabled: Network Level Authentication for RDP Disabled'
cve: ''
severity: 高危
type: ''
vendor: ''
product: RDP NLA Disabled
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/rdp-nla-disabled.yaml
biupoc_url: https://poc.biu.life/ti/_yCVXSFle-MUIeYSTacdVk35tE0pn6WLCirJHcrPn8w1VKGbz1MdSCa-6fzuZLhW7BP_5MBFCd_LOd6jsAZCsalWIqFWGyl7s_sy2mkkiAeHxg
references:
- https://learn.microsoft.com/en-us/answers/questions/2200025/disable-nla-network-level-authentication
- https://kb.parallels.com/en/123661
- https://www.elastic.co/guide/en/security/8.19/network-level-authentication-nla-disabled.html
- https://www.portnox.com/cybersecurity-101/authentication/network-level-authentication-nla/
- https://serverfault.com/questions/933322/safety-of-rdp-without-network-level-authentication
- https://www.strongdm.com/blog/network-level-authentication-nla
- https://gist.github.com/pingec/7b391a04412a7034bfb6
- https://retest.dk/vulnerabilities-base/terminal-services-doesnt-use-network-level-authentication-nla-only/?lang=en
- https://theitbros.com/remote-computer-requires-network-level-authentication-nla/
- https://learn.microsoft.com/en-us/troubleshoot/azure/virtual-machines/windows/cannot-connect-rdp-azure-vm
- https://github.com/Devolutions/RdpCredentialProvider
---

# rdp-nla-disabled: Network Level Authentication for RDP Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_yCVXSFle-MUIeYSTacdVk35tE0pn6WLCirJHcrPn8w1VKGbz1MdSCa-6fzuZLhW7BP_5MBFCd_LOd6jsAZCsalWIqFWGyl7s_sy2mkkiAeHxg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：RDP NLA Disabled
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if Network Level Authentication (NLA) for Remote Desktop Protocol is disabled, increasing the risk of unauthorized access.

## PoC

```yaml
id: rdp-nla-disabled

info:
  name: Network Level Authentication for RDP Disabled
  author: princechaddha
  severity: high
  description: Checks if Network Level Authentication (NLA) for Remote Desktop Protocol is disabled, increasing the risk of unauthorized access.
  impact: |
    Disabling NLA for RDP exposes the system to potential unauthorized remote access and brute force attacks.
  remediation: |
    Enable Network Level Authentication (NLA) to secure remote desktop connections.
  tags: windows,rdp,nla,authentication,code,windows-audit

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
      Get-ItemProperty -Path 'HKLM:\SYSTEM\CurrentControlSet\Control\Terminal Server\WinStations\RDP-Tcp' -Name 'UserAuthentication'

    matchers:
      - type: word
        words:
          - "UserAuthentication : 0"
# digest: 4a0a00473045022100c672fc3e3cf375ae4e1433961ce0415a469e3d0a75794d319c67c7c7ada0325d02207266cbbe50f25750e2a6e188396638919544e85e612d5a74217be7c45928ebcf:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_rdp-nla-disabled-network-level-authentication-for-rdp-disabled.yaml`](../../pocs/2025/2025_rdp-nla-disabled-network-level-authentication-for-rdp-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/rdp-nla-disabled.yaml
- https://learn.microsoft.com/en-us/answers/questions/2200025/disable-nla-network-level-authentication
- https://kb.parallels.com/en/123661
- https://www.elastic.co/guide/en/security/8.19/network-level-authentication-nla-disabled.html
- https://www.portnox.com/cybersecurity-101/authentication/network-level-authentication-nla/
- https://serverfault.com/questions/933322/safety-of-rdp-without-network-level-authentication
- https://www.strongdm.com/blog/network-level-authentication-nla
- https://gist.github.com/pingec/7b391a04412a7034bfb6
- https://retest.dk/vulnerabilities-base/terminal-services-doesnt-use-network-level-authentication-nla-only/?lang=en
- https://theitbros.com/remote-computer-requires-network-level-authentication-nla/
- https://learn.microsoft.com/en-us/troubleshoot/azure/virtual-machines/windows/cannot-connect-rdp-azure-vm
- https://github.com/Devolutions/RdpCredentialProvider
