---
title: 'ftp-directory-permission-check: FTP Directory Access Permission Check'
cve: ''
severity: 中危
type: ''
vendor: ''
product: ftp-directory-permission-check
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/kisa/ftp-directory-permission-check.yaml
biupoc_url: https://poc.biu.life/ti/vI60zGyJ8CuPSQ3Kr8xLdfrJQ-igQex0tCx_lpdfVRaHiKga8tVGGbYGlNt3ovylqn4Q3HlTIhnxHcrwNdkTcemaKxgBybJ2z2tUYDlN
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.5
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/generic/ftp-directory-permission-check.yaml
- https://superuser.com/questions/1031432/checking-permissions-of-ftp-on-server-that-possibly-does-not-allow-directory-li
- https://www.smeegesec.com/2012/10/checking-read-and-write-access-to-ftp.html
- https://stackoverflow.com/questions/10813363/ftpclient-check-permissions
- https://documentation.sas.com/doc/es/webeditorcdc/3.8/webeditorag/p14e8w0q4q2er6n1eo23bqseai3g.htm
- https://serverfault.com/questions/198307/setting-the-default-permissions-for-files-uploaded-via-ftp-to-a-directory
- https://help.one.com/hc/en-us/articles/360002087097-How-to-change-file-permissions-via-an-SFTP-or-FTP-client
---

# ftp-directory-permission-check: FTP Directory Access Permission Check

> 数据来源：[BiuPoC](https://poc.biu.life/ti/vI60zGyJ8CuPSQ3Kr8xLdfrJQ-igQex0tCx_lpdfVRaHiKga8tVGGbYGlNt3ovylqn4Q3HlTIhnxHcrwNdkTcemaKxgBybJ2z2tUYDlN) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：ftp-directory-permission-check
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that the FTP home directory does not include the "Everyone" group in its access permissions. Granting access to this group may allow unauthorized users to view, modify, or tamper with FTP files.

## PoC

```yaml
id: ftp-directory-permission-check

info:
  name: FTP Directory Access Permission Check
  author: nukunga[SungHyunJeon]
  severity: medium
  description: |
    Ensure that the FTP home directory does not include the "Everyone" group in its access permissions. Granting access to this group may allow unauthorized users to view, modify, or tamper with FTP files.
  impact: |
    Assigning access to the "Everyone" group for the FTP home directory can result in information exposure, file tampering, or unauthorized changes.
  remediation: |
    Remove the "Everyone" group from FTP home directory permissions using the following methods:
    - IIS Manager: Review and adjust the FTP site's home directory settings.
    - File Explorer: Right-click the directory, select "Properties" → go to the "Security" tab, and remove the "Everyone" group.
  reference:
    - https://isms.kisa.or.kr/main/csap/notice/?boardId=bbs_0000000000000004&mode=view&cntId=85
  tags: ftp,iis,security,windows,code,windows-audit,kisa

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
      # Define the FTP home directory path (adjust if necessary)
      $ftpHome = "C:\inetpub\ftproot"
      if (!(Test-Path $ftpHome)) {
          "FTP_HOME_DIRECTORY_NOT_FOUND"
          exit
      }
      # Retrieve the ACL for the FTP home directory
      $acl = Get-Acl $ftpHome
      $vulnerable = $false
      foreach ($ace in $acl.Access) {
          if ($ace.IdentityReference.ToString() -like "*Everyone*") {
              $vulnerable = $true
              break
          }
      }
      if ($vulnerable) {
          "FTP_HOME_DIRECTORY_EVERYONE_FOUND"
      } else {
          "FTP_HOME_DIRECTORY_NO_EVERYONE"
      }

    matchers:
      - type: word
        words:
          - "FTP_HOME_DIRECTORY_EVERYONE_FOUND"
# digest: 4b0a00483046022100d2fa5c4c6cbaa3343621441e4498d6bdf29509bfa9107ff0e9795621ba221137022100a9325c7ef8d03bfacfd7ca0a310e27544f6fb4fc5cb71566340282c780ca3717:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ftp-directory-permission-check-ftp-directory-access-permission-check.yaml`](../../pocs/2025/2025_ftp-directory-permission-check-ftp-directory-access-permission-check.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/kisa/ftp-directory-permission-check.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.5
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/generic/ftp-directory-permission-check.yaml
- https://superuser.com/questions/1031432/checking-permissions-of-ftp-on-server-that-possibly-does-not-allow-directory-li
- https://www.smeegesec.com/2012/10/checking-read-and-write-access-to-ftp.html
- https://stackoverflow.com/questions/10813363/ftpclient-check-permissions
- https://documentation.sas.com/doc/es/webeditorcdc/3.8/webeditorag/p14e8w0q4q2er6n1eo23bqseai3g.htm
- https://serverfault.com/questions/198307/setting-the-default-permissions-for-files-uploaded-via-ftp-to-a-directory
- https://help.one.com/hc/en-us/articles/360002087097-How-to-change-file-permissions-via-an-SFTP-or-FTP-client
