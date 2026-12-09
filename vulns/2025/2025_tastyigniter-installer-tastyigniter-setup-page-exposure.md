---
title: 'tastyigniter-installer: TastyIgniter Setup Page - Exposure'
cve: ''
severity: 高危
type: ''
vendor: tastyigniter
product: TastyIgniter Installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/tastyigniter-installer.yaml
biupoc_url: https://poc.biu.life/ti/ga7aLV8DgcOI3ZFAIy0_weh6GB7FDy3aPe9VEBCk-G3DFA3--bE1SQqzX0qSSnfIAxl3XZo2A1zk2U9p4s_kdJ-zRrFL-K7lESax
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/tastyigniter-installer.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.8.8
- https://github.com/dhiyaneshdk
- https://tastyigniter.com/docs/installation
- https://github.com/tastyigniter/setup
---

# tastyigniter-installer: TastyIgniter Setup Page - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ga7aLV8DgcOI3ZFAIy0_weh6GB7FDy3aPe9VEBCk-G3DFA3--bE1SQqzX0qSSnfIAxl3XZo2A1zk2U9p4s_kdJ-zRrFL-K7lESax) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：TastyIgniter Installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detects exposed TastyIgniter Setup page.

## PoC

```yaml
id: tastyigniter-installer

info:
  name: TastyIgniter Setup Page - Exposure
  author: DhiyaneshDK
  severity: high
  description: |
    Detects exposed TastyIgniter Setup page.
  reference:
    - https://tastyigniter.com/
  classification:
    cpe: cpe:2.3:a:tastyigniter:tastyigniter:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: tastyigniter
    product: tastyigniter
    fofa-query: body="TastyIgniter - Setup - License agreement"
  tags: misconfig,install,exposure,tastyigniter,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/setup/"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "TastyIgniter - Setup"

      - type: status
        status:
          - 200
# digest: 4a0a004730450221008abe746e7f78259f09aac73c1e446b19896e26d1d2c69bd209cfe1ac672f123802207adbeb7f82ea4166cb48db372c47a7b6b0a4a0a8e274656d854408226112a3f3:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_tastyigniter-installer-tastyigniter-setup-page-exposure.yaml`](../../pocs/2025/2025_tastyigniter-installer-tastyigniter-setup-page-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/tastyigniter-installer.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/tastyigniter-installer.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.8.8
- https://github.com/dhiyaneshdk
- https://tastyigniter.com/docs/installation
- https://github.com/tastyigniter/setup
