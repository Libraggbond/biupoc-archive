---
title: 'apache-pinot-config: Apache Pinot - Exposure'
cve: ''
severity: 中危
type: ''
vendor: apache
product: Apache Pinot
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/apache-pinot-config.yaml
biupoc_url: https://poc.biu.life/ti/WV9wEYXuiGa3O6aw7HpI7hI7_hpY_fvz1f7suttr8zSjH_8-lsToTzHEuDzilE-nubs2sAZAXCP1x5ojhfQ
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/apache-pinot-config.yaml
- https://github.com/Vulker111/JS-SCAN/blob/main/apache-pinot-config.yaml
- https://nvd.nist.gov/vuln/detail/CVE-2024-39676
- https://github.com/advisories/GHSA-8gj9-r4hv-3jjw
- https://lists.apache.org/thread/hsm0b2w8qr0sqy4rj1mfnnw286tslpzc
- https://docs.pinot.apache.org/reference/configuration-reference
---

# apache-pinot-config: Apache Pinot - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/WV9wEYXuiGa3O6aw7HpI7hI7_hpY_fvz1f7suttr8zSjH_8-lsToTzHEuDzilE-nubs2sAZAXCP1x5ojhfQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Apache Pinot
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detects if path Appconfigs of Apache Pinot web application is exposed, getting internal information about the configuration made.

## PoC

```yaml
id: apache-pinot-config

info:
  name: Apache Pinot - Exposure
  author: icarot
  severity: medium
  description: |
    Detects if path Appconfigs of Apache Pinot web application is exposed, getting internal information about the configuration made.
  classification:
    cpe: cpe:2.3:a:apache:pinot:*:*:*:*:*:*:*:*
  metadata:
    max-request: 1
    verified: true
    vendor: apache
    product: pinot
    shodan-query: title:"Apache Pinot"
  tags: config,exposure,pinot,apache,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/appconfigs"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '"systemConfig"'
          - '"pinotConfig"'
          - '"jvmConfig"'
        condition: and

      - type: word
        part: header
        words:
          - 'application/json'

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100a2ac31e376a5a089cdf49c09339edc360e5b5610444963b57f627211dce3db8d02207a4112dcd332e16cb8d7734398c222d6f4a6652791a4796b0de98db61aab02ac:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_apache-pinot-config-apache-pinot-exposure.yaml`](../../pocs/2025/2025_apache-pinot-config-apache-pinot-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/apache-pinot-config.yaml
- https://github.com/Vulker111/JS-SCAN/blob/main/apache-pinot-config.yaml
- https://nvd.nist.gov/vuln/detail/CVE-2024-39676
- https://github.com/advisories/GHSA-8gj9-r4hv-3jjw
- https://lists.apache.org/thread/hsm0b2w8qr0sqy4rj1mfnnw286tslpzc
- https://docs.pinot.apache.org/reference/configuration-reference
