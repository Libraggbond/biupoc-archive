---
title: 'basic-xss-prober: Basic XSS Prober - Cross-Site Scripting'
cve: ''
severity: 低危
type: ''
vendor: ''
product: Basic XSS Prober
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/generic/basic-xss-prober.yaml
biupoc_url: https://poc.biu.life/ti/Ql2GvZeeN_i8k_XJU8xWxnvx4inmoRFHC-AZaU8NX2ShZmp6yD6lkTfaaVX00HJ6gLfZ5X1-Oj5b7sqikxTJvwboYwh_ekmReSA
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/master/vulnerabilities/generic/basic-xss-prober.yaml
- https://github.com/projectdiscovery/nuclei-templates
- https://github.com/projectdiscovery/nuclei/issues/1507
- https://github.com/projectdiscovery/nuclei-templates/issues/4897
- https://s4e.io/tools/basic-xss-prober
- https://raw.githubusercontent.com/projectdiscovery/nuclei-templates/master/vulnerabilities/generic/basic-xss-prober.yaml
- https://artemis-scanner.readthedocs.io/en/latest/user-guide/configuration.html
---

# basic-xss-prober: Basic XSS Prober - Cross-Site Scripting

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Ql2GvZeeN_i8k_XJU8xWxnvx4inmoRFHC-AZaU8NX2ShZmp6yD6lkTfaaVX00HJ6gLfZ5X1-Oj5b7sqikxTJvwboYwh_ekmReSA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Basic XSS Prober
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

A cross-site scripting vulnerability was discovered via generic testing. Manual testing is needed to verify exploitation.

## PoC

```yaml
id: basic-xss-prober

info:
  name: Basic XSS Prober - Cross-Site Scripting
  author: nadino,geeknik
  severity: low
  description: A cross-site scripting vulnerability was discovered via generic testing. Manual testing is needed to verify exploitation.
  # Basic XSS prober
  # Manual testing needed for exploitation
  metadata:
    max-request: 1
  tags: xss,generic,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/%61%27%22%3e%3c%69%6e%6a%65%63%74%61%62%6c%65%3e"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "\"><injectable>"
        part: body

      - type: word
        words:
          - "text/html"
        part: header

      - type: status
        status:
          - 200
# digest: 490a00463044022062f3076bedb228eed9471e1d4435dde291a9ec5f4a0d077d492a19984511fd060220747c91fdc1b38cca7233c6efb9284c5cf4ca4204bcda47d64268b81a815a6d5c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_basic-xss-prober-basic-xss-prober-cross-site-scripting.yaml`](../../pocs/2025/2025_basic-xss-prober-basic-xss-prober-cross-site-scripting.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/generic/basic-xss-prober.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/master/vulnerabilities/generic/basic-xss-prober.yaml
- https://github.com/projectdiscovery/nuclei-templates
- https://github.com/projectdiscovery/nuclei/issues/1507
- https://github.com/projectdiscovery/nuclei-templates/issues/4897
- https://s4e.io/tools/basic-xss-prober
- https://raw.githubusercontent.com/projectdiscovery/nuclei-templates/master/vulnerabilities/generic/basic-xss-prober.yaml
- https://artemis-scanner.readthedocs.io/en/latest/user-guide/configuration.html
