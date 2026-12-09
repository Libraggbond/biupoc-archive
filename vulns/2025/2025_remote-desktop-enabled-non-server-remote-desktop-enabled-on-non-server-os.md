---
title: 'remote-desktop-enabled-non-server: Remote Desktop Enabled on Non-Server OS'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Remote Desktop
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/remote-desktop-enabled-non-server.yaml
biupoc_url: https://poc.biu.life/ti/2-IyyFYMZb7l711Orjq9k-wjWy5uO8kNELCGUCtM5SBnKKP9FamDihESYYXIsRvQa_d_w08CzEDnSetIEKh2_K2Y34_yPIFboW2hzKpa-2bYDfw
references:
- https://nuclei-templates.com/vulnerability/dast/
- https://learn.microsoft.com/en-us/windows-server/remote/remote-desktop-services/remotepc/remote-desktop-allow-access
- https://www.techtarget.com/searchvirtualdesktop/tip/How-to-enable-RDP-remotely-with-several-different-methods
- https://learn.microsoft.com/en-us/windows-server/remote/remote-desktop-services/remotepc/remote-desktop-allow-outside-access
- https://www.helpwire.app/blog/enable-remote-desktop-remotely/
- https://www.starwindsoftware.com/blog/remotely-enable-remote-desktop-another-computer/
---

# remote-desktop-enabled-non-server: Remote Desktop Enabled on Non-Server OS

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2-IyyFYMZb7l711Orjq9k-wjWy5uO8kNELCGUCtM5SBnKKP9FamDihESYYXIsRvQa_d_w08CzEDnSetIEKh2_K2Y34_yPIFboW2hzKpa-2bYDfw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Remote Desktop
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if Remote Desktop is enabled on workstation editions where it’s not required.

## PoC

```yaml
id: remote-desktop-enabled-non-server

info:
  name: Remote Desktop Enabled on Non-Server OS
  author: princechaddha
  severity: high
  description: Checks if Remote Desktop is enabled on workstation editions where it’s not required.
  impact: |
    Enabling Remote Desktop on non-server OS could lead to unauthorized remote access.
  remediation: |
    Disable Remote Desktop on non-server editions to reduce the risk of remote attacks.
  tags: windows,remote-desktop,network,code,windows-audit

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
      Get-ItemProperty -Path 'HKLM:\System\CurrentControlSet\Control\Terminal Server' -Name 'fDenyTSConnections'

    matchers:
      - type: word
        words:
          - "0"
# digest: 4a0a0047304502201d0ee23af404b6fa975496e74a984410ab981d8586a2bee9874179878c7b740a0221008d791fa3f2d885e2e961a1c709f25e9e3e4dd13a5faa44e1e9ad660b4395e5f4:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_remote-desktop-enabled-non-server-remote-desktop-enabled-on-non-server-os.yaml`](../../pocs/2025/2025_remote-desktop-enabled-non-server-remote-desktop-enabled-on-non-server-os.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/remote-desktop-enabled-non-server.yaml
- https://nuclei-templates.com/vulnerability/dast/
- https://learn.microsoft.com/en-us/windows-server/remote/remote-desktop-services/remotepc/remote-desktop-allow-access
- https://www.techtarget.com/searchvirtualdesktop/tip/How-to-enable-RDP-remotely-with-several-different-methods
- https://learn.microsoft.com/en-us/windows-server/remote/remote-desktop-services/remotepc/remote-desktop-allow-outside-access
- https://www.helpwire.app/blog/enable-remote-desktop-remotely/
- https://www.starwindsoftware.com/blog/remotely-enable-remote-desktop-another-computer/
