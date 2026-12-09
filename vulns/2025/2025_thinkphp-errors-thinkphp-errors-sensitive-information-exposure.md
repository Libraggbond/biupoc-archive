---
title: 'thinkphp-errors: ThinkPHP Errors - Sensitive Information Exposure'
cve: ''
severity: 中危
type: ''
vendor: thinkphp
product: thinkphp-errors
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/thinkphp-errors.yaml
biupoc_url: https://poc.biu.life/ti/t5Q0r_4n2_xD-XJf3duHxZGSpk34jU3c-6qp9QYbADQ_58hfmvDHo0tgXE4n-1XyPZ3fN-NroGY52sczFLkSKMEd7KEBJgaspJnfsyKRlT2Hef4
references:
- https://www.scribd.com/document/750003702/nykaa
- https://beaglesecurity.com/blog/vulnerability/thinkphp-5-0-9-information-disclosure.html
- https://www.sentinelone.com/vulnerability-database/cve-2022-25481/
- https://s4e.io/tools/thinkphp-information-disclosure
- https://pentest-tools.com/vulnerabilities-exploits/thinkphp-5024-information-disclosure_3648
- https://app.opencve.io/cve/?vendor=thinkphp
- https://github.com/Lyther/VulnDiscover/blob/master/Web/ThinkPHP_InfoLeak.md
- https://nvd.nist.gov/vuln/detail/CVE-2022-25481
- https://www.tenable.com/blog/thinkphp-remote-code-execution-vulnerability-used-to-deploy-variety-of-malware-cve-2018-20062
- https://www.sonicwall.com/blog/thinkphp-remote-code-execution-rce-bug-is-actively-being-exploited
---

# thinkphp-errors: ThinkPHP Errors - Sensitive Information Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/t5Q0r_4n2_xD-XJf3duHxZGSpk34jU3c-6qp9QYbADQ_58hfmvDHo0tgXE4n-1XyPZ3fN-NroGY52sczFLkSKMEd7KEBJgaspJnfsyKRlT2Hef4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：thinkphp-errors
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

fofa: app="ThinkPHP" && title="System Error"

## PoC

```yaml
id: thinkphp-errors

info:
  name: ThinkPHP Errors - Sensitive Information Exposure
  author: j4vaovo
  severity: medium
  description: ThinkPHP error is leaking sensitive info.
  classification:
    cpe: cpe:2.3:a:thinkphp:thinkphp:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: thinkphp
    product: thinkphp
    fofa-query: app="ThinkPHP" && title="System Error"
  tags: thinkphp,misconfig,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "_DATABASE</td>"
          - "_USERNAME</td>"
          - "_PASSWORD</td>"
        condition: and

      - type: word
        part: body
        words:
          - "<title>系统发生错误</title>"
          - "<title>System Error</title>"
        condition: or

      - type: word
        part: body
        words:
          - "Exception"
          - "REQUEST_TIME"
        condition: and

      - type: status
        status:
          - 200
          - 500
          - 404
        condition: or
# digest: 4b0a00483046022100de233de8af095f0d91f09fe976404ad85de6100038aba425a52cbcbe96d8613b02210099d0e8b0c2c5994b69a79005a85c2385376a4acebcbc758751d7fcb77abfbf43:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_thinkphp-errors-thinkphp-errors-sensitive-information-exposure.yaml`](../../pocs/2025/2025_thinkphp-errors-thinkphp-errors-sensitive-information-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/thinkphp-errors.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://beaglesecurity.com/blog/vulnerability/thinkphp-5-0-9-information-disclosure.html
- https://www.sentinelone.com/vulnerability-database/cve-2022-25481/
- https://s4e.io/tools/thinkphp-information-disclosure
- https://pentest-tools.com/vulnerabilities-exploits/thinkphp-5024-information-disclosure_3648
- https://app.opencve.io/cve/?vendor=thinkphp
- https://github.com/Lyther/VulnDiscover/blob/master/Web/ThinkPHP_InfoLeak.md
- https://nvd.nist.gov/vuln/detail/CVE-2022-25481
- https://www.tenable.com/blog/thinkphp-remote-code-execution-vulnerability-used-to-deploy-variety-of-malware-cve-2018-20062
- https://www.sonicwall.com/blog/thinkphp-remote-code-execution-rce-bug-is-actively-being-exploited
