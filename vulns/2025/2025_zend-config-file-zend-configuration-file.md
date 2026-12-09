---
title: 'zend-config-file: Zend Configuration File'
cve: ''
severity: 高危
type: ''
vendor: ''
product: zend-config-file
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/zend-config-file.yaml
biupoc_url: https://poc.biu.life/ti/KVhNlRhg9ajL__bXGX277YtkLToku3aFwD9bxiPYotpMZIgfNBaoqKZa0ifzZC0Y65DGAqU6pnA_fhY
references:
- https://github.com/zendframework/zend-config
- https://packagist.org/packages/zendframework/zend-config
- https://docs.zendframework.com/zend-config/
- https://zf2-docs.readthedocs.io/en/latest/modules/zend.config.introduction.html
- https://docs.zendframework.com/zend-config/reader/
- https://docs.zendframework.com/zend-config/writer/
- https://github.com/zf1/zend-config
- https://stackoverflow.com/questions/38589349/where-zend-framework-config-file
- https://zendframework.github.io/
- https://projectdiscovery/nuclei-templates/blob/main/exposures/configs/zend-config-file.yaml
---

# zend-config-file: Zend Configuration File

> 数据来源：[BiuPoC](https://poc.biu.life/ti/KVhNlRhg9ajL__bXGX277YtkLToku3aFwD9bxiPYotpMZIgfNBaoqKZa0ifzZC0Y65DGAqU6pnA_fhY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：zend-config-file
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Zend configuration file was exposed.

## PoC

```yaml
id: zend-config-file

info:
  name: Zend Configuration File
  author: pdteam,geeknik,Akokonunes
  severity: high
  description: Zend configuration file was exposed.
  metadata:
    max-request: 13
  tags: config,exposure,zend,php,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}{{paths}}"
    payloads:
      paths:
        - "/application/configs/application.ini"
        - "/admin/configs/application.ini"
        - "/application.ini"
        - "/aplicacao/application/configs/application.ini"
        - "/cloudexp/application/configs/application.ini"
        - "/cms/application/configs/application.ini"
        - "/moto/application/configs/application.ini"
        - "/Partners/application/configs/application.ini"
        - "/radio/application/configs/application.ini"
        - "/seminovos/application/configs/application.ini"
        - "/shop/application/configs/application.ini"
        - "/site_cg/application/configs/application.ini"
        - "/slr/application/configs/application.ini"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: regex
        regex:
          - "db.*(.password).*="
          - "db.*(.username).*="
        condition: and

      - type: word
        words:
          - "text/plain"
        part: header

      - type: status
        status:
          - 200
# digest: 4b0a004830460221008a32d2f8a3f4780d7afd6e6051b866d9cf9ff3bd40cc98ca39e363591e7f5dc802210084886850ff6667c9b68d81e273a035f1f02d8e4940ca8ab3b90183ad229b0a2e:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_zend-config-file-zend-configuration-file.yaml`](../../pocs/2025/2025_zend-config-file-zend-configuration-file.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/zend-config-file.yaml
- https://github.com/zendframework/zend-config
- https://packagist.org/packages/zendframework/zend-config
- https://docs.zendframework.com/zend-config/
- https://zf2-docs.readthedocs.io/en/latest/modules/zend.config.introduction.html
- https://docs.zendframework.com/zend-config/reader/
- https://docs.zendframework.com/zend-config/writer/
- https://github.com/zf1/zend-config
- https://stackoverflow.com/questions/38589349/where-zend-framework-config-file
- https://zendframework.github.io/
- https://projectdiscovery/nuclei-templates/blob/main/exposures/configs/zend-config-file.yaml
