---
title: 'cakephp-config: CakePHP Configuration File - Detect'
cve: ''
severity: 中危
type: ''
vendor: cakephp
product: cakephp-config
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/cakephp-config.yaml
biupoc_url: https://poc.biu.life/ti/485j5XvBkmpuAeIY9Rqsk21n0GTfUTOn7hv68GIoeOMHs-L97MzGsJDYFoiwJjYvFSTixBgW3PhxqCkwQKd3hMucsaQZ7g
references:
- https://github.com/projectdiscovery/nuclei-templates
- https://nuclei-templates.com/vulnerability/dast/
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/
- https://book.cakephp.org/3.x/development/configuration.html
- https://github.com/projectdiscovery/nuclei-templates/search?q=cakephp
---

# cakephp-config: CakePHP Configuration File - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/485j5XvBkmpuAeIY9Rqsk21n0GTfUTOn7hv68GIoeOMHs-L97MzGsJDYFoiwJjYvFSTixBgW3PhxqCkwQKd3hMucsaQZ7g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：cakephp-config
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

CakePHP configuration file was detected.

## PoC

```yaml
id: cakephp-config

info:
  name: CakePHP Configuration File - Detect
  author: DhiyaneshDk
  severity: medium
  description: CakePHP configuration file was detected.
  reference:
    - https://book.cakephp.org/phinx/0/en/configuration.html
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
    cpe: cpe:2.3:a:cakephp:cakephp:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 2
    shodan-query: html:"phinx.yml"
    product: cakephp
    vendor: cakephp
  tags: files,exposure,config,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/phinx.yml"
      - "{{BaseURL}}/phinx.yaml"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "host:"
          - "name:"
          - "pass:"
          - "adapter:"
        condition: and

      - type: status
        status:
          - 200
# digest: 490a00463044022068b33cca6d00b950d4ab921ecfb9c71a86ad6eeda7de5abe7207c24f8c1d4099022026be76061dbfd584f33d184256e17573d8ae634def126209465d90a721077919:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_cakephp-config-cakephp-configuration-file-detect.yaml`](../../pocs/2025/2025_cakephp-config-cakephp-configuration-file-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/cakephp-config.yaml
- https://github.com/projectdiscovery/nuclei-templates
- https://nuclei-templates.com/vulnerability/dast/
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/
- https://book.cakephp.org/3.x/development/configuration.html
- https://github.com/projectdiscovery/nuclei-templates/search?q=cakephp
