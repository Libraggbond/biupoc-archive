---
title: 'ftp-anonymous-check: Anonymous FTP Disabled Check'
cve: ''
severity: 中危
type: ''
vendor: ''
product: ftp anonymous check
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/kisa/ftp-anonymous-check.yaml
biupoc_url: https://poc.biu.life/ti/QRGTh5Jrdn1FnljrJCtHKi4j6M1WDyHQgcCh395j8n2FufXTdqw0qkFWAo4wsCE4blURxlGOHV_aEuZkgeP88Q
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.5
- https://unix.stackexchange.com/questions/53614/how-to-ensure-that-anonymous-ftp-has-been-disabled-on-a-solaris-10-system
- https://www.tenable.com/plugins/nessus/10079
- https://nmap.org/nsedoc/scripts/ftp-anon.html
- https://learn.microsoft.com/en-us/iis/configuration/system.applicationhost/sites/site/ftpserver/security/authentication/anonymousauthentication
- https://www.hostgator.com/help/article/how-to-disable-anonymous-ftp
- https://hackviser.com/tactics/pentesting/services/ftp
- https://github.com/MIISTERC/ftp-scan
- https://medium.com/@karisallan237/anonymous-ftp-pentest-2eeaee790d41
- https://www.techtarget.com/whatis/definition/anonymous-FTP-File-Transfer-Protocol
---

# ftp-anonymous-check: Anonymous FTP Disabled Check

> 数据来源：[BiuPoC](https://poc.biu.life/ti/QRGTh5Jrdn1FnljrJCtHKi4j6M1WDyHQgcCh395j8n2FufXTdqw0qkFWAo4wsCE4blURxlGOHV_aEuZkgeP88Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：ftp anonymous check
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that anonymous FTP authentication is disabled on all FTP sites. Allowing anonymous access permits unauthenticated users to connect, which can lead to serious security vulnerabilities.

## PoC

```yaml
id: ftp-anonymous-check

info:
  name: Anonymous FTP Disabled Check
  author: nukunga[SungHyunJeon]
  severity: medium
  description: |
    Ensure that anonymous FTP authentication is disabled on all FTP sites. Allowing anonymous access permits unauthenticated users to connect, which can lead to serious security vulnerabilities.
  impact: |
    If anonymous FTP is enabled, attackers can bypass authentication and potentially gain unauthorized access to FTP resources, posing a significant security risk.
  remediation: |
    Disable anonymous FTP authentication using IIS Manager:
    - Open IIS Manager.
    - Navigate to the FTP site → FTP Authentication.
    - Set "Anonymous Authentication" to Disabled.
  reference:
    - https://isms.kisa.or.kr/main/csap/notice/?boardId=bbs_0000000000000004&mode=view&cntId=85
  tags: ftp,iis,security,code,windows-audit,kisa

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
      Import-Module WebAdministration -ErrorAction SilentlyContinue
      $ftpSites = Get-ChildItem IIS:\Sites | Where-Object { $_.Bindings.Collection.Protocol -eq "ftp" }
      $vulnerable = $false
      foreach ($site in $ftpSites) {
          $anonAuth = Get-WebConfigurationProperty -pspath "MACHINE/WEBROOT/APPHOST/$($site.Name)" -filter "system.ftpServer/security/authentication/anonymousAuthentication" -name "enabled" -ErrorAction SilentlyContinue
          if ($anonAuth -eq $true) {
              $vulnerable = $true
              break
          }
      }
      if ($vulnerable) {
          "ANONYMOUS_FTP_ENABLED"
      } else {
          "ANONYMOUS_FTP_DISABLED"
      }

    matchers:
      - type: word
        words:
          - "ANONYMOUS_FTP_ENABLED"
# digest: 4a0a00473045022100a7c487be6ab61661f88bb5bc891f8f13a6c552b7ccd2a368b5c39189358fe452022018c475e6e9d30bb1f170fb3eeac3fc47d562758aec1e44e887f744dfcd7140b0:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ftp-anonymous-check-anonymous-ftp-disabled-check.yaml`](../../pocs/2025/2025_ftp-anonymous-check-anonymous-ftp-disabled-check.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/kisa/ftp-anonymous-check.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.5
- https://unix.stackexchange.com/questions/53614/how-to-ensure-that-anonymous-ftp-has-been-disabled-on-a-solaris-10-system
- https://www.tenable.com/plugins/nessus/10079
- https://nmap.org/nsedoc/scripts/ftp-anon.html
- https://learn.microsoft.com/en-us/iis/configuration/system.applicationhost/sites/site/ftpserver/security/authentication/anonymousauthentication
- https://www.hostgator.com/help/article/how-to-disable-anonymous-ftp
- https://hackviser.com/tactics/pentesting/services/ftp
- https://github.com/MIISTERC/ftp-scan
- https://medium.com/@karisallan237/anonymous-ftp-pentest-2eeaee790d41
- https://www.techtarget.com/whatis/definition/anonymous-FTP-File-Transfer-Protocol
