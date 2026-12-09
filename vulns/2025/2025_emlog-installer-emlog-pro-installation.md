---
title: 'emlog-installer: Emlog Pro - Installation'
cve: ''
severity: 高危
type: ''
vendor: ''
product: emlog
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/emlog-installer.yaml
biupoc_url: https://poc.biu.life/ti/sUh03F_E67azdMvqyt7dszDh0lg1YWzQrWicLgFzc4dFXybD06BjoGLb5SNLEY41AyXZLctjdl3TLA
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates
- https://www.emlog.net/docs/install/
- https://www.emlog.net/
- https://emlog.dev/download
- https://github.com/emlog/emlog
- https://www.emlog.pro/
- https://www.emlog.net/docs/changelog/
---

# emlog-installer: Emlog Pro - Installation

> 数据来源：[BiuPoC](https://poc.biu.life/ti/sUh03F_E67azdMvqyt7dszDh0lg1YWzQrWicLgFzc4dFXybD06BjoGLb5SNLEY41AyXZLctjdl3TLA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：emlog
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Emlog Pro Installation page has been exposed.

## PoC

```yaml
id: emlog-installer

info:
  name: Emlog Pro - Installation
  author: ritikchaddha
  severity: high
  description: |
    Emlog Pro Installation page has been exposed.
  metadata:
    max-request: 1
    verified: true
    fofa-query: title="emlog"
  tags: emlog,install,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/install.php"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '>MySQL'
          - 'install.php?action=install'
          - 'emlog'
        condition: and
        case-insensitive: true

      - type: status
        status:
          - 200
# digest: 4a0a004730450221008d9158725ff8b39eaac45ecc7f39d174b61ec455b0d92dda88f189eef01294b302206b49d32364cfbb66706318f79a6ae0fb7d7bd7da678caa6f16166eb3b7f1bb19:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_emlog-installer-emlog-pro-installation.yaml`](../../pocs/2025/2025_emlog-installer-emlog-pro-installation.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/emlog-installer.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates
- https://www.emlog.net/docs/install/
- https://www.emlog.net/
- https://emlog.dev/download
- https://github.com/emlog/emlog
- https://www.emlog.pro/
- https://www.emlog.net/docs/changelog/
