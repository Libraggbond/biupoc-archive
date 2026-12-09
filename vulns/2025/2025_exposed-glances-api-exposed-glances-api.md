---
title: 'exposed-glances-api: Exposed Glances API'
cve: ''
severity: 低危
type: ''
vendor: ''
product: Glances API
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/exposed-glances-api.yaml
biupoc_url: https://poc.biu.life/ti/4gpTORZLGymX9bd_71uTG4ziN4joj-TRg2HsppCtkeUdGamDGBiFesCF1bgv7mVTAYYUr35wFw
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/exposures/logs/exposed-glances-api.yaml
- https://github.com/nicolargo/glances/security/advisories/GHSA-wvxv-4j8q-4wjq
- https://glances.readthedocs.io/en/latest/api/restful.html
- https://github.com/nicolargo/glances
- https://github.com/advisories/GHSA-wvxv-4j8q-4wjq
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v8.4.1
---

# exposed-glances-api: Exposed Glances API

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4gpTORZLGymX9bd_71uTG4ziN4joj-TRg2HsppCtkeUdGamDGBiFesCF1bgv7mVTAYYUr35wFw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Glances API
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Glances is a cross-platform system monitoring tool written in Python.

## PoC

```yaml
id: exposed-glances-api

info:
  name: Exposed Glances API
  author: princechaddha
  severity: low
  description: Glances is a cross-platform system monitoring tool written in Python.
  reference:
    - https://nicolargo.github.io/glances/
  metadata:
    max-request: 1
  tags: glances,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: status
        status:
          - 200

      - type: word
        words:
          - 'title">Glances</title>'
          - 'glances.config'
          - '<glances></glances>'
        part: body
        condition: and
# digest: 4a0a00473045022100d6681af2286ef5fe32abd626a03f1e3be50c859a2105b1ab983fdfff617f8dae02201476f422094f20688d9f1e7378449e6ac61863f50db883d17cfda605eedb6f81:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_exposed-glances-api-exposed-glances-api.yaml`](../../pocs/2025/2025_exposed-glances-api-exposed-glances-api.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/exposed-glances-api.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/exposures/logs/exposed-glances-api.yaml
- https://github.com/nicolargo/glances/security/advisories/GHSA-wvxv-4j8q-4wjq
- https://glances.readthedocs.io/en/latest/api/restful.html
- https://github.com/nicolargo/glances
- https://github.com/advisories/GHSA-wvxv-4j8q-4wjq
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v8.4.1
