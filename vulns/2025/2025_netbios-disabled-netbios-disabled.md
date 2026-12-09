---
title: 'netbios-disabled: NetBIOS Disabled'
cve: ''
severity: 中危
type: ''
vendor: ''
product: netbios-disabled
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/netbios-disabled.yaml
biupoc_url: https://poc.biu.life/ti/aBqyW-_ovxr-vHR2nkJUQTW069QQXJ3LlwV0XFfHhshmHW2WuEqI_akHzIZGTP03F8o-nso
references:
- https://learn.microsoft.com/en-us/troubleshoot/windows-server/networking/disable-netbios-tcp-ip-using-dhcp
- https://blog.alexmags.com/posts/disable-netbios
- https://calcomsoftware.com/disable-netbios-on-windows-servers/
- https://superuser.com/questions/1926469/is-there-any-way-to-truly-disable-netbios-prevent-it-from-being-re-applied-to-ad
- https://www.vicarius.io/vsociety/posts/disable-netbios-over-tcpip-windows-hardening
- https://github.com/hvs-consulting/disable-netbios
- https://4sysops.com/archives/disable-netbios-in-windows-networks/
- https://community.spiceworks.com/t/disabling-netbios-on-all-devices/692240
- https://www.reddit.com/r/Windows11/comments/qrvzu4/disabling_netbios_improved_my_network_reduced_my/
---

# netbios-disabled: NetBIOS Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/aBqyW-_ovxr-vHR2nkJUQTW069QQXJ3LlwV0XFfHhshmHW2WuEqI_akHzIZGTP03F8o-nso) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：netbios-disabled
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Determine if NetBIOS over TCP/IP is disabled on all network adapters.

## PoC

```yaml
id: netbios-disabled

info:
  name: NetBIOS Disabled
  author: princechaddha
  severity: medium
  description: Determine if NetBIOS over TCP/IP is disabled on all network adapters.
  impact: |
    Enabling NetBIOS can expose systems to network-related attacks such as traffic interception and spoofing.
  remediation: |
    Disable NetBIOS on all network adapters to mitigate potential security risks.
  tags: windows,netbios,network,security,code,windows-audit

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
      $netbiosStatus = Get-WmiObject Win32_NetworkAdapterConfiguration | Where-Object { $_."TCP/IPNetBIOSOptions" -ne 2 }
      if ($netbiosStatus) {"NetBIOS is misconfigured or enabled"} else {"NetBIOS is correctly disabled"}

    matchers:
      - type: word
        words:
          - "NetBIOS is misconfigured or enabled"
# digest: 4b0a00483046022100e85ea6c57f3fa56e4736caaaf47eb109b51ee0978b66cc95ba1ab671560af6cc022100ffcdeb9d0c8013bea7ebdb1cd2a83b1f0224854dfa78c19017a6c5270b12f646:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_netbios-disabled-netbios-disabled.yaml`](../../pocs/2025/2025_netbios-disabled-netbios-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/netbios-disabled.yaml
- https://learn.microsoft.com/en-us/troubleshoot/windows-server/networking/disable-netbios-tcp-ip-using-dhcp
- https://blog.alexmags.com/posts/disable-netbios
- https://calcomsoftware.com/disable-netbios-on-windows-servers/
- https://superuser.com/questions/1926469/is-there-any-way-to-truly-disable-netbios-prevent-it-from-being-re-applied-to-ad
- https://www.vicarius.io/vsociety/posts/disable-netbios-over-tcpip-windows-hardening
- https://github.com/hvs-consulting/disable-netbios
- https://4sysops.com/archives/disable-netbios-in-windows-networks/
- https://community.spiceworks.com/t/disabling-netbios-on-all-devices/692240
- https://www.reddit.com/r/Windows11/comments/qrvzu4/disabling_netbios_improved_my_network_reduced_my/
