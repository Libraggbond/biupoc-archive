---
title: 'adiscon-loganalyzer: Adiscon LogAnalyzer - Information Disclosure'
cve: ''
severity: 高危
type: ''
vendor: adiscon
product: Adiscon LogAnalyzer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/adiscon-loganalyzer.yaml
biupoc_url: https://poc.biu.life/ti/IR_c6D4m5_VZ0TBvkFPNrCL83G6gfXOMmiFKVkkweLgKzHv2bqa5gz6wz1qxYILPT3mtcCVK7b_dWsmQsGeue8SSdV5FxifNbq0b_og
references:
- https://nvd.nist.gov/vuln/detail/CVE-2014-6070
- https://loganalyzer.adiscon.com/security-advisories/loganalyzer-vulnerabilities/
- https://cve.imfht.com/detail/CVE-2021-31738?lang=en
- https://cve.imfht.com/detail/CVE-2014-6070?lang=en
- https://www.cvedetails.com/product/22472/Adiscon-Loganalyzer.html?vendor_id=1937
---

# adiscon-loganalyzer: Adiscon LogAnalyzer - Information Disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/IR_c6D4m5_VZ0TBvkFPNrCL83G6gfXOMmiFKVkkweLgKzHv2bqa5gz6wz1qxYILPT3mtcCVK7b_dWsmQsGeue8SSdV5FxifNbq0b_og) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Adiscon LogAnalyzer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Adiscon LogAnalyzer was discovered. Adiscon LogAnalyzer is a web interface to syslog and other network event data. It provides easy browsing and analysis of real-time network events and reporting services.

## PoC

```yaml
id: adiscon-loganalyzer

info:
  name: Adiscon LogAnalyzer - Information Disclosure
  author: geeknik
  severity: high
  description: Adiscon LogAnalyzer was discovered. Adiscon LogAnalyzer is a web interface to syslog and other network event data. It provides easy browsing and analysis of real-time network events and reporting services.
  reference:
    - https://loganalyzer.adiscon.com/
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N
    cvss-score: 7.5
    cwe-id: CWE-200
    cpe: cpe:2.3:a:adiscon:loganalyzer:*:*:*:*:*:*:*:*
  metadata:
    max-request: 1
    vendor: adiscon
    product: loganalyzer
  tags: adiscon,loganalyzer,syslog,exposure,panel,discovery

http:
  - method: GET
    path:
      - '{{BaseURL}}'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'Adiscon LogAnalyzer'
          - 'value="SYSLOG"'
          - 'value="EVTRPT"'
          - 'value="WEBLOG"'
        condition: and

      - type: status
        status:
          - 200

      - type: word
        part: header
        words:
          - 'text/html'
# digest: 490a0046304402206f0a6283f05e7ec31506219c8c97b6b44a95ea238393ac8f0effb3c30428df990220549d9101a507cf0d89e58f6e3b48a83b9a3c545c2bbffdafb641788727c09dd4:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_adiscon-loganalyzer-adiscon-loganalyzer-information-disclosure.yaml`](../../pocs/2025/2025_adiscon-loganalyzer-adiscon-loganalyzer-information-disclosure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/adiscon-loganalyzer.yaml
- https://nvd.nist.gov/vuln/detail/CVE-2014-6070
- https://loganalyzer.adiscon.com/security-advisories/loganalyzer-vulnerabilities/
- https://cve.imfht.com/detail/CVE-2021-31738?lang=en
- https://cve.imfht.com/detail/CVE-2014-6070?lang=en
- https://www.cvedetails.com/product/22472/Adiscon-Loganalyzer.html?vendor_id=1937
