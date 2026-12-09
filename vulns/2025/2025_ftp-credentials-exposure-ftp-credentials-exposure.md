---
title: 'ftp-credentials-exposure: FTP Credentials Exposure'
cve: ''
severity: 高危
type: ''
vendor: wftpserver
product: ftp credentials exposure
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/ftp-credentials-exposure.yaml
biupoc_url: https://poc.biu.life/ti/yfLZIWSFnDLz8fZgnWZLXUHDBsbvme6GcugxWENaIMI5aOvEjhc5QpW4_eb9ax40OXhTYM-6XQj2b2Iv
references:
- https://www.akto.io/test/ftp-credentials-exposure
- https://censys.com/blog/ftp-exposure-brief/
- https://securityscorecard.com/blog/ftp-security-risks/
- https://hackerone.com/reports/235216
- https://www.upguard.com/blog/file-transfer
- https://www.securityweek.com/thousands-of-websites-hijacked-using-compromised-ftp-credentials/
- https://www.clouddefense.ai/cve/2023/CVE-2023-28089
- https://github.com/Sechunt3r/mix_templates/blob/main/ftp-credentials-exposure.yaml
- https://artemis-scanner.readthedocs.io/en/latest/user-guide/configuration.html
- https://www.acunetix.com/blog/releases/acunetix-web-vulnerability-scanner-v9-5-build-20140602-includes-new-checks-vulnerabilities-web-applications-web-platforms/
- https://www.rapid7.com/blog/post/2020/09/04/nicer-protocol-deep-dive-internet-exposure-of-ftp/
- https://dev.to/satyam_rastogi/ftp-plaintext-exposure-3m-unencrypted-servers-active-exploitation-1ddn
- https://www.gitguardian.com/remediation/ftp-credential
---

# ftp-credentials-exposure: FTP Credentials Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/yfLZIWSFnDLz8fZgnWZLXUHDBsbvme6GcugxWENaIMI5aOvEjhc5QpW4_eb9ax40OXhTYM-6XQj2b2Iv) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：ftp credentials exposure
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

FTP credentials were detected.

## PoC

```yaml
id: ftp-credentials-exposure

info:
  name: FTP Credentials Exposure
  author: pikpikcu
  severity: high
  description: FTP credentials were detected.
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N
    cvss-score: 7.5
    cwe-id: CWE-200
    cpe: cpe:2.3:a:wftpserver:wing_ftp_server:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    google-query: inurl:"/ftpsync.settings"
    product: wing_ftp_server
    vendor: wftpserver
  tags: config,ftp,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/ftpsync.settings"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "FTPSync"
          - "overwrite_newer_prevention"
          - "default_folder_permissions"
        condition: and

      - type: status
        status:
          - 200
# digest: 490a0046304402203243e5e46110f8396ae7b4074d12aba17b1a8a38a138af9972fa7942162873ba022025e5168d461685a31cdb5b948614d198b97d6edc95014d7680fbfd9943088692:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ftp-credentials-exposure-ftp-credentials-exposure.yaml`](../../pocs/2025/2025_ftp-credentials-exposure-ftp-credentials-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/ftp-credentials-exposure.yaml
- https://www.akto.io/test/ftp-credentials-exposure
- https://censys.com/blog/ftp-exposure-brief/
- https://securityscorecard.com/blog/ftp-security-risks/
- https://hackerone.com/reports/235216
- https://www.upguard.com/blog/file-transfer
- https://www.securityweek.com/thousands-of-websites-hijacked-using-compromised-ftp-credentials/
- https://www.clouddefense.ai/cve/2023/CVE-2023-28089
- https://github.com/Sechunt3r/mix_templates/blob/main/ftp-credentials-exposure.yaml
- https://artemis-scanner.readthedocs.io/en/latest/user-guide/configuration.html
- https://www.acunetix.com/blog/releases/acunetix-web-vulnerability-scanner-v9-5-build-20140602-includes-new-checks-vulnerabilities-web-applications-web-platforms/
- https://www.rapid7.com/blog/post/2020/09/04/nicer-protocol-deep-dive-internet-exposure-of-ftp/
- https://dev.to/satyam_rastogi/ftp-plaintext-exposure-3m-unencrypted-servers-active-exploitation-1ddn
- https://www.gitguardian.com/remediation/ftp-credential
