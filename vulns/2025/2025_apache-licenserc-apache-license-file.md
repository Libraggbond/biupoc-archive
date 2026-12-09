---
title: 'apache-licenserc: Apache License File'
cve: ''
severity: 低危
type: ''
vendor: apache
product: Apache
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/apache-licenserc.yaml
biupoc_url: https://poc.biu.life/ti/2pLc7kQ5u3SshxxvGC5DadoIZsNHKwIFASGt8ALai2OoDkVMjt0Mo4Jht6XKz6yPtVQKqWA
references:
- https://www.apache.org/licenses/LICENSE-2.0.txt
- https://www.apache.org/licenses/LICENSE-2.0
- https://www.apache.org/legal/apply-license.html
- https://en.wikipedia.org/wiki/Apache_License
- https://spdx.org/licenses/Apache-2.0.html
- https://opensource.org/licenses/Apache-2.0
- https://www.apache.org/licenses/
- https://vladimirgorej.com/blog/how-to-apply-apache2-license-to-your-open-source-software-project/
- https://snyk.io/articles/apache-license/
- https://fossa.com/blog/open-source-licenses-101-apache-license-2-0/
---

# apache-licenserc: Apache License File

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2pLc7kQ5u3SshxxvGC5DadoIZsNHKwIFASGt8ALai2OoDkVMjt0Mo4Jht6XKz6yPtVQKqWA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Apache
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Apache License file is exposed.

## PoC

```yaml
id: apache-licenserc

info:
  name: Apache License File
  author: DhiyaneshDk
  severity: low
  description: Apache License file is exposed.
  metadata:
    verified: true
    max-request: 1
  tags: exposure,file,apache,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/.licenserc.yaml'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'header:'
          - 'license:'
          - 'copyright-owner:'
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a00473045022043f588dbefd26d5823cd66d4bf8df0ca4c441f35c607c13be5874d82b22a7dfb0221008e61e6616239545cc19f0451073830b03b2d3ea4ed775e4d30711defdec98fa9:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_apache-licenserc-apache-license-file.yaml`](../../pocs/2025/2025_apache-licenserc-apache-license-file.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/apache-licenserc.yaml
- https://www.apache.org/licenses/LICENSE-2.0.txt
- https://www.apache.org/licenses/LICENSE-2.0
- https://www.apache.org/legal/apply-license.html
- https://en.wikipedia.org/wiki/Apache_License
- https://spdx.org/licenses/Apache-2.0.html
- https://opensource.org/licenses/Apache-2.0
- https://www.apache.org/licenses/
- https://vladimirgorej.com/blog/how-to-apply-apache2-license-to-your-open-source-software-project/
- https://snyk.io/articles/apache-license/
- https://fossa.com/blog/open-source-licenses-101-apache-license-2-0/
