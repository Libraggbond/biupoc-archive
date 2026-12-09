---
title: 'sam-file-access-control: SAM File Access Control Check'
cve: ''
severity: 中危
type: ''
vendor: ''
product: sam file access control
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/kisa/sam-file-access-control.yaml
biupoc_url: https://poc.biu.life/ti/4I-iLTMs_qfE3hSspXeDqWWsbshmxE6mkPbfYRaNf_abf76-mdNsRPgn0GrRzuwC4AzVedAKb57oV6c6HNBWPf7P3W9a
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.5
- https://guide.ncloud-docs.com/docs/en/ssc-ossecuritychecker
- https://research.splunk.com/endpoint/57551656-ebdb-11eb-afdf-acde48001122/
- https://attack.mitre.org/techniques/T1003/002/
- https://en.wikipedia.org/wiki/Security_Account_Manager
- https://www.lsoft.net/posts/what-is-a-sam-file/
- https://www.rapid7.com/blog/post/2021/07/21/microsoft-sam-file-readability-cve-2021-36934-what-you-need-to-know/
- https://www.blumira.com/blog/sam-database-vulnerability
---

# sam-file-access-control: SAM File Access Control Check

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4I-iLTMs_qfE3hSspXeDqWWsbshmxE6mkPbfYRaNf_abf76-mdNsRPgn0GrRzuwC4AzVedAKb57oV6c6HNBWPf7P3W9a) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：sam file access control
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure the SAM file (%SystemRoot%\system32\config\SAM) is secured so that only the Administrators and SYSTEM groups have full access.The presence of permissions for any other users or groups represents a potential security vulnerability.

## PoC

```yaml
id: sam-file-access-control

info:
  name: SAM File Access Control Check
  author: nukunga[SungHyunJeon]
  severity: medium
  description: |
    Ensure the SAM file (%SystemRoot%\system32\config\SAM) is secured so that only the Administrators and SYSTEM groups have full access.The presence of permissions for any other users or groups represents a potential security vulnerability.
  impact: |
    If users or groups besides Administrators and SYSTEM have access to the SAM file, attackers could exploit this to obtain sensitive password data, raising the risk of password-based attacks.
  remediation: |
    Revoke any permissions assigned to users or groups other than Administrators and SYSTEM by:
    - Running the command: > cacls %systemroot%\system32\config\SAM /remove:g [UserOrGroup]
    - Or by adjusting the permissions through File Explorer.
  reference:
    - https://isms.kisa.or.kr/main/csap/notice/?boardId=bbs_0000000000000004&mode=view&cntId=85
  tags: sam,account-management,code,windows-audit,kisa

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
      $samPath = "$env:SystemRoot\system32\config\SAM"
      if (-Not (Test-Path $samPath)) {
          "SAM_FILE_NOT_FOUND"
          exit
      }
      # Retrieve the ACL for the SAM file
      $acl = Get-Acl $samPath
      # Define allowed identities (variations may exist)
      $allowed = @("BUILTIN\Administrators", "Administrators", "NT AUTHORITY\SYSTEM", "SYSTEM")
      $vulnerable = $false
      foreach ($ace in $acl.Access) {
          $account = $ace.IdentityReference.ToString()
          if ($allowed -notcontains $account) {
              $vulnerable = $true
              break
          }
      }
      if ($vulnerable) {
          "SAM_ACCESS_VULNERABLE"
      } else {
          "SAM_ACCESS_COMPLIANT"
      }

    matchers:
      - type: word
        words:
          - "SAM_ACCESS_VULNERABLE"
# digest: 490a00463044022040dec32d4771631e7b3d39511a48983e2fadad35eb9c1c0ddd873fbdf3d204ab02203870f2731378bab592f0218f083a88ca737324ef53a99f9a182488e58c645970:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_sam-file-access-control-sam-file-access-control-check.yaml`](../../pocs/2025/2025_sam-file-access-control-sam-file-access-control-check.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/kisa/sam-file-access-control.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.5
- https://guide.ncloud-docs.com/docs/en/ssc-ossecuritychecker
- https://research.splunk.com/endpoint/57551656-ebdb-11eb-afdf-acde48001122/
- https://attack.mitre.org/techniques/T1003/002/
- https://en.wikipedia.org/wiki/Security_Account_Manager
- https://www.lsoft.net/posts/what-is-a-sam-file/
- https://www.rapid7.com/blog/post/2021/07/21/microsoft-sam-file-readability-cve-2021-36934-what-you-need-to-know/
- https://www.blumira.com/blog/sam-database-vulnerability
