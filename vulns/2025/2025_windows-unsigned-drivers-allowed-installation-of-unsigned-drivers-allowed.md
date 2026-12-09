---
title: 'windows-unsigned-drivers-allowed: Installation of Unsigned Drivers Allowed'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: windows
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/windows-unsigned-drivers-allowed.yaml
biupoc_url: https://poc.biu.life/ti/26QsxOW4_2UANJJnUEQKwsBbwl4x4fx6XhEywpZqMbXjE0i2y4NdO7ZY-i3mu-fiws0ya_MQevS2INk2AyFvNonIZNOjQDm68n2MFQyQz3qfuF0
references:
- https://learn.microsoft.com/en-us/windows-hardware/drivers/install/installing-an-unsigned-driver-during-development-and-test
- https://support.viewsonic.com/en/support/solutions/articles/33000252416-how-to-install-unsigned-drivers-in-windows-10
- https://www.tenforums.com/tutorials/156602-how-enable-disable-driver-signature-enforcement-windows-10-a.html
- https://www.advancedinstaller.com/install-unsigned-drivers-windows-10-11.html
- https://learn.microsoft.com/en-us/answers/questions/3225144/installation-of-unsigned-drivers
- https://www.ultimatewindowssecurity.com/wiki/page.aspx?spid=DevicesUnsigned
- https://matthewvaneerde.wordpress.com/2011/09/14/how-to-install-unsigned-drivers/
- https://superuser.com/questions/1515917/win10-can-install-an-unsigned-driver-but-it-disables-it-after-reboot
- https://photobyte.org/installing-unsigned-drivers-on-windows-10-or-11/
- https://www.robwillis.info/2012/03/how-to-installing-unsigned-drivers-on-windows-7-x64/
---

# windows-unsigned-drivers-allowed: Installation of Unsigned Drivers Allowed

> 数据来源：[BiuPoC](https://poc.biu.life/ti/26QsxOW4_2UANJJnUEQKwsBbwl4x4fx6XhEywpZqMbXjE0i2y4NdO7ZY-i3mu-fiws0ya_MQevS2INk2AyFvNonIZNOjQDm68n2MFQyQz3qfuF0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：windows
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if the system allows the installation of unsigned drivers.

## PoC

```yaml
id: windows-unsigned-drivers-allowed

info:
  name: Installation of Unsigned Drivers Allowed
  author: princechaddha
  severity: high
  description: Checks if the system allows the installation of unsigned drivers.
  impact: |
    Allowing unsigned drivers increases the risk of malware or poorly constructed drivers being installed.
  remediation: |
    Only allow the installation of signed drivers.
  tags: windows,code,windows-audit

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
      (Get-ItemProperty -Path 'HKLM:\SOFTWARE\Microsoft\Driver Signing').Policy

    matchers:
      - type: word
        words:
          - "0"
# digest: 4a0a0047304502205c34de5dd6d8c0762ca2828e0fc7163e8090d96c0c6e1f6237bd9a6513ee44a4022100d5553746eb9dd3112ba30b44714e63db07f5560c4f18eb9e7194d3a270f8e37b:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_windows-unsigned-drivers-allowed-installation-of-unsigned-drivers-allowed.yaml`](../../pocs/2025/2025_windows-unsigned-drivers-allowed-installation-of-unsigned-drivers-allowed.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/windows-unsigned-drivers-allowed.yaml
- https://learn.microsoft.com/en-us/windows-hardware/drivers/install/installing-an-unsigned-driver-during-development-and-test
- https://support.viewsonic.com/en/support/solutions/articles/33000252416-how-to-install-unsigned-drivers-in-windows-10
- https://www.tenforums.com/tutorials/156602-how-enable-disable-driver-signature-enforcement-windows-10-a.html
- https://www.advancedinstaller.com/install-unsigned-drivers-windows-10-11.html
- https://learn.microsoft.com/en-us/answers/questions/3225144/installation-of-unsigned-drivers
- https://www.ultimatewindowssecurity.com/wiki/page.aspx?spid=DevicesUnsigned
- https://matthewvaneerde.wordpress.com/2011/09/14/how-to-install-unsigned-drivers/
- https://superuser.com/questions/1515917/win10-can-install-an-unsigned-driver-but-it-disables-it-after-reboot
- https://photobyte.org/installing-unsigned-drivers-on-windows-10-or-11/
- https://www.robwillis.info/2012/03/how-to-installing-unsigned-drivers-on-windows-7-x64/
