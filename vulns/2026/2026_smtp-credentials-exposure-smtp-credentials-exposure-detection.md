---
title: 'smtp-credentials-exposure: SMTP Credentials Exposure - Detection'
cve: ''
severity: 高危
type: ''
vendor: ''
product: smtp credentials exposure
published: '2026-01-08'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/smtp-credentials-exposure.yaml
biupoc_url: https://poc.biu.life/ti/rn22aJoiJG9qJ6B-BJuqk2ZgSvnmaSw7ZZhPnlF4tE1oXgNpQEd0AFGYHLTSprMVogtY6HI3huq_xq8tNhQOhDTVtoNvZHoHOUI
references:
- https://pentest-tools.com/vulnerabilities-exploits/smtp-credentials-exposure_28500
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/20760925746
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.7
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/generic/smtp-credentials-exposure.yaml
- https://stack.watch/vuln/CVE-2023-3251/
- https://cert.kenet.or.ke/cve-2024-55196-gophish-imap-smtp-credentials-exposure
- https://www.cvedetails.com/cve/CVE-2024-34882/
---

# smtp-credentials-exposure: SMTP Credentials Exposure - Detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/rn22aJoiJG9qJ6B-BJuqk2ZgSvnmaSw7ZZhPnlF4tE1oXgNpQEd0AFGYHLTSprMVogtY6HI3huq_xq8tNhQOhDTVtoNvZHoHOUI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：smtp credentials exposure
- **收录日期**：2026-01-08
- **PoC 状态**：Public

## 描述

Detects exposed SMTP credentials (username and password) in a webpage's HTML or JavaScript source code.

## PoC

```yaml
id: smtp-credentials-exposure

info:
  name: SMTP Credentials Exposure - Detection
  author: pussycat0x
  severity: high
  description: |
    Detects exposed SMTP credentials (username and password) in a webpage's HTML or JavaScript source code.
  metadata:
    verified: true
    shodan-query: html:"smtp_password"
    max-request: 1
  tags: exposure,smtp,config,credentials,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    host-redirects: true
    max-redirects: 2

    matchers:
      - type: dsl
        dsl:
          - contains_all(body, "smtp_username","smtp_password")
          - status_code == 200
        condition: and

    extractors:
      - type: regex
        part: body
        name: username
        group: 1
        regex:
          - smtp_username":"(.*?)"
          - <smtp_username>(.*)</smtp_username>
        internal: true

      - type: regex
        part: body
        name: password
        group: 1
        regex:
          - smtp_password":"(.*?)"
          - <smtp_password>(.*)</smtp_password>
        internal: true

      - type: dsl
        dsl:
          - '"Username: "+ username'
          - '"PASSWORD: "+ password'
# digest: 4a0a00473045022008a9cbbfba1896423a064de23c8b0e385c2d8dabd4c11bee662fe0ac33b5f072022100f09a197bab75ed3dd4f0f0ca80af0da422ddc9883f47d25efb83bcd23ff2619b:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_smtp-credentials-exposure-smtp-credentials-exposure-detection.yaml`](../../pocs/2026/2026_smtp-credentials-exposure-smtp-credentials-exposure-detection.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/smtp-credentials-exposure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/smtp-credentials-exposure_28500
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/20760925746
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.7
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/generic/smtp-credentials-exposure.yaml
- https://stack.watch/vuln/CVE-2023-3251/
- https://cert.kenet.or.ke/cve-2024-55196-gophish-imap-smtp-credentials-exposure
- https://www.cvedetails.com/cve/CVE-2024-34882/
