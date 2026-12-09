---
title: 'xxljob-panel: XXLJOB Admin Login Panel - Detect'
cve: ''
severity: 低危
type: ''
vendor: ''
product: xxljob-panel
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/xxljob-panel.yaml
biupoc_url: https://poc.biu.life/ti/Wi6ZO-IYOtRi31WKO5qJKcwaqjQN3XmEeL40kAKgAfYO7nCYvre8CeIDtzxUTmmYuBW9pbMWd1xf0KHkrx3Urt1xTA
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/xxljob-panel.yaml
---

# xxljob-panel: XXLJOB Admin Login Panel - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Wi6ZO-IYOtRi31WKO5qJKcwaqjQN3XmEeL40kAKgAfYO7nCYvre8CeIDtzxUTmmYuBW9pbMWd1xf0KHkrx3Urt1xTA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：xxljob-panel
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

XXLJOB admin login panel was detected.shodan: http.favicon.hash:1691956220fofa: icon_hash="1691956220"

## PoC

```yaml
id: xxljob-panel

info:
  name: XXLJOB Admin Login Panel - Detect
  author: pdteam,daffainfo,ritikchaddha
  severity: info
  verified: true
  description: |-
    XXLJOB admin login panel was detected.
    shodan: http.favicon.hash:1691956220
    fofa: icon_hash="1691956220"
  tags: panel,xxljob,login
  created: 2023/07/06

rules:
  r0:
    request:
      method: GET
      path: /xxl-job-admin/toLogin
    expression: response.status == 200 && response.body.bcontains(b'<a><b>XXL</b>JOB</a>')
    extractors:
      - type: regex
        extractor:
          ext1: '"\"admin_version\":\"(?P<admin_version>.*?)\"".bsubmatch(response.raw)'
          admin_version: ext1["admin_version"]
  r1:
    request:
      method: GET
      path: /toLogin
    expression: response.status == 200 && response.body.bcontains(b'<a><b>XXL</b>JOB</a>')
    extractors:
      - type: regex
        extractor:
          ext1: '"\"admin_version\":\"(?P<admin_version>.*?)\"".bsubmatch(response.raw)'
          admin_version: ext1["admin_version"]
expression: r0() || r1()
```

独立文件：[`pocs/2025/2025_xxljob-panel-xxljob-admin-login-panel-detect.yaml`](../../pocs/2025/2025_xxljob-panel-xxljob-admin-login-panel-detect.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/xxljob-panel.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/xxljob-panel.yaml
