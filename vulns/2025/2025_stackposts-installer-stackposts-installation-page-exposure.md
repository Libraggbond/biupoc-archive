---
title: 'stackposts-installer: StackPosts Installation Page - Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: stackposts-installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/stackposts-installer.yaml
biupoc_url: https://poc.biu.life/ti/DXJ4wxGEyn8_LaABbbHdZJMf6bvpdS8ojkLFT9G99IPl5kAfojNsyjdRqwZ4gDxRXLZDSyu8WYIEycfv1SrW1jbL9Dx_0jmtvk7Y
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/installer/stackposts-installer.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.8.8
- https://github.com/projectdiscovery/nuclei-templates
- https://doc.stackposts.com/docs/stackposts-v9/installation/
- https://doc.stackposts.com/docs/stackposts/install/
- https://stackposts.com/product-detail/stackposts-social-media-marketing-saas-platform
---

# stackposts-installer: StackPosts Installation Page - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/DXJ4wxGEyn8_LaABbbHdZJMf6bvpdS8ojkLFT9G99IPl5kAfojNsyjdRqwZ4gDxRXLZDSyu8WYIEycfv1SrW1jbL9Dx_0jmtvk7Y) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：stackposts-installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detects exposed StackPosts installation page.

## PoC

```yaml
id: stackposts-installer

info:
  name: StackPosts Installation Page - Exposure
  author: DhiyaneshDK
  severity: high
  description: |
    Detects exposed StackPosts installation page.
  reference:
    - https://codecanyon.net/item/stackposts-social-marketing-tool/21747459
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"Install - StackPosts"
    fofa-query: icon_hash="700046539"
  tags: misconfig,install,exposure,stackposts,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/install/index.php"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Install - StackPosts - Social Marketing Tools"

      - type: status
        status:
          - 200
# digest: 4a0a0047304502206e8ca3eff567b873ff8186a5156e83a768bf221e888891d716d276e5a256a077022100b71f5a1cc679a0f2610e6cdabe5ad7baee1a0285e6f5b070bd4c66961b60d9e6:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_stackposts-installer-stackposts-installation-page-exposure.yaml`](../../pocs/2025/2025_stackposts-installer-stackposts-installation-page-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/stackposts-installer.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/installer/stackposts-installer.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.8.8
- https://github.com/projectdiscovery/nuclei-templates
- https://doc.stackposts.com/docs/stackposts-v9/installation/
- https://doc.stackposts.com/docs/stackposts/install/
- https://stackposts.com/product-detail/stackposts-social-media-marketing-saas-platform
