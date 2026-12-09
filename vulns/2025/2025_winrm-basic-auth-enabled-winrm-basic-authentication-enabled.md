---
title: 'winrm-basic-auth-enabled: WinRM Basic Authentication Enabled'
cve: ''
severity: 高危
type: ''
vendor: ''
product: winrm-basic-auth-enabled
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/winrm-basic-auth-enabled.yaml
biupoc_url: https://poc.biu.life/ti/OpVDIudDt9n886iYE6snMkOJQDhqjXLlJYHfzYYEISpcr5A83jtG45cPvdE2U9ekaJDXVgkyj-CItcpULQkD0j-mwANnGSo9HadA7A
references:
- https://learn.microsoft.com/en-us/windows/win32/winrm/authentication-for-remote-connections
- https://gist.github.com/mapbutcher/6016861
- https://knowledgebase.paloaltonetworks.com/KCSArticleDetail?id=kA14u000000oMgiCAE
- https://techdocs.broadcom.com/us/en/vmware-cis/aria/aria-automation/8-14/vro-using-plug-ins-8-14/using-the-powershell-plug-in/configuring-the-powershell-plug-in/configuring-winrm.html
- https://learn.microsoft.com/en-us/answers/questions/864212/getting-error-message-the-winrm-client-cannot-proc
- https://o365reports.com/connect-exchange-online-powershell-without-enabling-winrm-basic-auth/
- http://www.hurryupandwait.io/blog/understanding-and-troubleshooting-winrm-connection-and-authentication-a-thrill-seekers-guide-to-adventure
- https://github.com/microsoft/Microsoft365DSC/issues/2879
- https://techcommunity.microsoft.com/blog/exchange/understanding-the-different-versions-of-exchange-online-powershell-modules-and-b/3394487
---

# winrm-basic-auth-enabled: WinRM Basic Authentication Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/OpVDIudDt9n886iYE6snMkOJQDhqjXLlJYHfzYYEISpcr5A83jtG45cPvdE2U9ekaJDXVgkyj-CItcpULQkD0j-mwANnGSo9HadA7A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：winrm-basic-auth-enabled
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Verifies if Windows Remote Management (WinRM) allows basic (unencrypted) authentication.

## PoC

```yaml
id: winrm-basic-auth-enabled

info:
  name: WinRM Basic Authentication Enabled
  author: princechaddha
  severity: high
  description: Verifies if Windows Remote Management (WinRM) allows basic (unencrypted) authentication.
  impact: |
    Basic authentication can expose credentials in plaintext, allowing attackers to intercept and exploit sensitive information.
  remediation: |
    Disable Basic authentication and configure secure authentication mechanisms like Kerberos or certificate-based authentication.
  tags: windows,winrm,code,windows-audit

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
      (Get-Item WSMan:\localhost\Service\Auth).Basic

    matchers:
      - type: word
        words:
          - "True"
# digest: 4b0a00483046022100f3185ab678a6dff3ee5c08b99d3534d6b7ad0bf7dbf2a0365e5f8c91a068fa52022100afd466435dea03d41aa09289f0700ad342dc7b3b21570c6fbfc735bbc6771c41:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_winrm-basic-auth-enabled-winrm-basic-authentication-enabled.yaml`](../../pocs/2025/2025_winrm-basic-auth-enabled-winrm-basic-authentication-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/winrm-basic-auth-enabled.yaml
- https://learn.microsoft.com/en-us/windows/win32/winrm/authentication-for-remote-connections
- https://gist.github.com/mapbutcher/6016861
- https://knowledgebase.paloaltonetworks.com/KCSArticleDetail?id=kA14u000000oMgiCAE
- https://techdocs.broadcom.com/us/en/vmware-cis/aria/aria-automation/8-14/vro-using-plug-ins-8-14/using-the-powershell-plug-in/configuring-the-powershell-plug-in/configuring-winrm.html
- https://learn.microsoft.com/en-us/answers/questions/864212/getting-error-message-the-winrm-client-cannot-proc
- https://o365reports.com/connect-exchange-online-powershell-without-enabling-winrm-basic-auth/
- http://www.hurryupandwait.io/blog/understanding-and-troubleshooting-winrm-connection-and-authentication-a-thrill-seekers-guide-to-adventure
- https://github.com/microsoft/Microsoft365DSC/issues/2879
- https://techcommunity.microsoft.com/blog/exchange/understanding-the-different-versions-of-exchange-online-powershell-modules-and-b/3394487
