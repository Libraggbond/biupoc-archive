---
title: 'phpunit-result-cache-exposure: PHPUnit Result Cache File Exposure'
cve: ''
severity: 低危
type: ''
vendor: phpunit_project
product: phpunit
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/phpunit-result-cache-exposure.yaml
biupoc_url: https://poc.biu.life/ti/HIAa9tqSMg49C5OFczj2m0TFQuYBOJ_BDYXUUvW4nPASUjvBZydAndIRtuJealtOGE1f0wsj9Zlp0rQpyoSqpxH0iQouf94Fz2n4Cyg
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/phpunit-result-cache-exposure.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.0.7
- https://www.scribd.com/document/750003702/nykaa
- https://nuclei-templates.com/vulnerability/dast/
- https://stackoverflow.com/questions/55091768/what-is-phpunit-result-cache
- https://github.com/sebastianbergmann/phpunit/issues/3587
- https://docs.phpunit.de/en/12.5/configuration.html
- https://github.com/sebastianbergmann/phpunit/issues/3237
---

# phpunit-result-cache-exposure: PHPUnit Result Cache File Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/HIAa9tqSMg49C5OFczj2m0TFQuYBOJ_BDYXUUvW4nPASUjvBZydAndIRtuJealtOGE1f0wsj9Zlp0rQpyoSqpxH0iQouf94Fz2n4Cyg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：phpunit
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

PHPUnit cache file is exposed.

## PoC

```yaml
id: phpunit-result-cache-exposure

info:
  name: PHPUnit Result Cache File Exposure
  author: DhiyaneshDk
  severity: low
  description: PHPUnit cache file is exposed.
  classification:
    cpe: cpe:2.3:a:phpunit_project:phpunit:*:*:*:*:-:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: phpunit_project
    product: phpunit
    shodan-query: ".phpunit.result.cache"
  tags: config,exposure,devops,files,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/.phpunit.result.cache"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '"defects"'

      - type: status
        status:
          - 200
# digest: 490a00463044022056ff37382f01a271ffdf207f1cfd446562af0746c4ba71b23f4abc742ec4f01d02201a2e3209e88bebfa25c4f4a70220edda454a7f84478e84b636b8bd07857855c5:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_phpunit-result-cache-exposure-phpunit-result-cache-file-exposure.yaml`](../../pocs/2025/2025_phpunit-result-cache-exposure-phpunit-result-cache-file-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/phpunit-result-cache-exposure.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.0.7
- https://www.scribd.com/document/750003702/nykaa
- https://nuclei-templates.com/vulnerability/dast/
- https://stackoverflow.com/questions/55091768/what-is-phpunit-result-cache
- https://github.com/sebastianbergmann/phpunit/issues/3587
- https://docs.phpunit.de/en/12.5/configuration.html
- https://github.com/sebastianbergmann/phpunit/issues/3237
