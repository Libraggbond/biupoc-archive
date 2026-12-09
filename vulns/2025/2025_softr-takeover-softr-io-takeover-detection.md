---
title: 'softr-takeover: Softr.io Takeover Detection'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Softr.io
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/softr-takeover.yaml
biupoc_url: https://poc.biu.life/ti/n4w9hJJW2dk5eSqlil0AlZhR8xDjY6nsFJDtGUafAOkxuHyDgqJ3lmnfac_SQtM99LG-OpbdMTyD6YU
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/softr-takeover.yaml
- https://mygit.osfipin.com/release/152181209
- https://www.scribd.com/document/750003702/nykaa
- https://cheatsheetseries.owasp.org/cheatsheets/Subdomain_Takeover_Prevention_Cheat_Sheet.html
- https://hadrian.io/blog/how-attackers-use-subdomain-takeovers-for-seo-poisoning
- https://bitpanic.medium.com/automating-subdomain-takeover-detection-a-step-by-step-guide-30d692f70752
- https://www.honeybadger.io/blog/subdomain-takeover/
---

# softr-takeover: Softr.io Takeover Detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/n4w9hJJW2dk5eSqlil0AlZhR8xDjY6nsFJDtGUafAOkxuHyDgqJ3lmnfac_SQtM99LG-OpbdMTyD6YU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Softr.io
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: softr-takeover

info:
  name: Softr.io Takeover Detection
  author: philippedelteil
  severity: high
  reference:
    - https://github.com/EdOverflow/can-i-take-over-xyz/issues/352
    - https://docs.softr.io/custom-domain-and-publishing/9qTmU2Lj8Gnpr1Ue6dEAkX/add-a-custom-domain-to-your-app/93K5bLJN3n91MRo9uRGdAf
  metadata:
    max-request: 1
  tags: takeover,softr,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: dsl
        dsl:
          - Host != ip

      - type: word
        words:
          - 'The application you were looking for was built on Softr'
          - 'Get started with Softr'
        condition: and

      - type: status
        status:
          - 404

    extractors:
      - type: dsl
        dsl:
          - cname
# digest: 4a0a00473045022062fde4736c9db70e99b575524d6d70d4b80d100b426215782b1b99c2a6e8d29f02210081e9bbad3e328edc20484fcdfb041ba53a100a11a8bd1937cc3d2a6f7aed071a:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_softr-takeover-softr-io-takeover-detection.yaml`](../../pocs/2025/2025_softr-takeover-softr-io-takeover-detection.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/softr-takeover.yaml
- https://mygit.osfipin.com/release/152181209
- https://www.scribd.com/document/750003702/nykaa
- https://cheatsheetseries.owasp.org/cheatsheets/Subdomain_Takeover_Prevention_Cheat_Sheet.html
- https://hadrian.io/blog/how-attackers-use-subdomain-takeovers-for-seo-poisoning
- https://bitpanic.medium.com/automating-subdomain-takeover-detection-a-step-by-step-guide-30d692f70752
- https://www.honeybadger.io/blog/subdomain-takeover/
