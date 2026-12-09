---
title: 'phinx-config: Phinx Configuration Exposure'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Phinx
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/phinx-config.yaml
biupoc_url: https://poc.biu.life/ti/lhssvvAxObh3uoQlxCMhlHEdHYzQ0UwaskKeZg6eHHJsOG6DIfEr5NatKsqKh9XSitlwooMLur4FFi6x
references:
- https://www.tenable.com/plugins/was/113433
- https://book.cakephp.org/phinx/0/en/configuration.html
- https://netlor-phinx.readthedocs.io/en/latest/configuration.html
- https://github.com/cakephp/phinx/issues/1137
- https://github.com/cakephp/phinx/issues/1796
---

# phinx-config: Phinx Configuration Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/lhssvvAxObh3uoQlxCMhlHEdHYzQ0UwaskKeZg6eHHJsOG6DIfEr5NatKsqKh9XSitlwooMLur4FFi6x) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Phinx
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Phinx configuration file was exposed.

## PoC

```yaml
id: phinx-config

info:
  name: Phinx Configuration Exposure
  author: DhiyaneshDk
  severity: medium
  description: Phinx configuration file was exposed.
  reference:
    - https://book.cakephp.org/phinx/0/en/configuration.html
    - https://github.com/cakephp/phinx
    - https://www.tenable.com/plugins/was/113433
    - https://phinx.org/
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"phinx.yml"
  tags: devops,exposure,files,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/phinx.yml"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'paths:'
          - 'environments:'
          - 'development:'
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a00473045022025a1e3a0c5dc9b1404bb696f8a8c362a785fa70fdc8bc8f965cd5be871a00787022100dcaab109c11880652700764794dc3e4d936bef78ccae24c09b6ac9c775bc79de:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_phinx-config-phinx-configuration-exposure.yaml`](../../pocs/2025/2025_phinx-config-phinx-configuration-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/phinx-config.yaml
- https://www.tenable.com/plugins/was/113433
- https://book.cakephp.org/phinx/0/en/configuration.html
- https://netlor-phinx.readthedocs.io/en/latest/configuration.html
- https://github.com/cakephp/phinx/issues/1137
- https://github.com/cakephp/phinx/issues/1796
