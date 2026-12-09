---
title: 'readthedocs-takeover: Read the Docs Takeover Detection'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Read the Docs Takeover
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/readthedocs-takeover.yaml
biupoc_url: https://poc.biu.life/ti/57Yhs7ZZRCRSjwyi682MgBPHGLou0JhsLfAZFDJWu810QFMB8zrau0l1uyzYqZLdgvQiZUfP1PSvG2ZledAMy5Dk06UK
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/readthedocs-takeover.yaml
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/160
- https://github.com/ping-0day/templates/blob/main/readthedocs-takeover.yaml
- https://blog.shashank.co/2020/07/subdomain-takeover-using-readthedocs.html
- https://readthedocs.org/projects/subdomain-takeover-poc/
---

# readthedocs-takeover: Read the Docs Takeover Detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/57Yhs7ZZRCRSjwyi682MgBPHGLou0JhsLfAZFDJWu810QFMB8zrau0l1uyzYqZLdgvQiZUfP1PSvG2ZledAMy5Dk06UK) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Read the Docs Takeover
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Read the Docs takeover was detected.

## PoC

```yaml
id: readthedocs-takeover

info:
  name: Read the Docs Takeover Detection
  author: pdteam
  severity: high
  description: Read the Docs takeover was detected.
  reference:
    - https://github.com/EdOverflow/can-i-take-over-xyz/issues/160
  metadata:
    max-request: 1
  tags: takeover,readthedocs,vuln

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
          - unknown to Read the Docs

    extractors:
      - type: dsl
        dsl:
          - cname
# digest: 4a0a00473045022100e919c40a6b727beca9c304900b536079517119c3f50e8357e8959a934e5b864702202cb14d7c79d2a9840a5afbdd60662d5ab632eec117a2d4e3525e5698eef074e6:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_readthedocs-takeover-read-the-docs-takeover-detection.yaml`](../../pocs/2025/2025_readthedocs-takeover-read-the-docs-takeover-detection.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/readthedocs-takeover.yaml
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/160
- https://github.com/ping-0day/templates/blob/main/readthedocs-takeover.yaml
- https://blog.shashank.co/2020/07/subdomain-takeover-using-readthedocs.html
- https://readthedocs.org/projects/subdomain-takeover-poc/
