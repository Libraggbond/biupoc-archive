---
title: 'piwigo-detect: Piwigo Detect'
cve: ''
severity: 低危
type: ''
vendor: ''
product: Piwigo Detect
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/piwigo-detect.yaml
biupoc_url: https://poc.biu.life/ti/xrqGFWi7hcWeRCJHYGPky32ek6CEVFp542jkMEn09JvPQayUAYt40pdRZ4kO
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/technologies/piwigo-detect.yaml
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/exposed-panels/piwigo-panel.yaml
- https://piwigo.org/
- https://github.com/Piwigo/piwigo-tag-recognition
- https://doc.piwigo.org/tags-in-piwigo/tag-recognition-plugin-piwigo
- https://piwigo.org/ext/
- https://piwigo.com/blog/2025/05/21/piwigo-ai-artificial-intelligence-is-coming-to-piwigo/
---

# piwigo-detect: Piwigo Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xrqGFWi7hcWeRCJHYGPky32ek6CEVFp542jkMEn09JvPQayUAYt40pdRZ4kO) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Piwigo Detect
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Piwigo login panel was detected.

## PoC

```yaml
id: piwigo-detect

info:
  name: Piwigo Detect
  author: zan8in
  severity: info
  verified: true
  description: |-
    Piwigo login panel was detected.
  tags: panel,piwigo
  created: 2023/11/30

rules:
  r0:
    request:
      method: GET
      path: /identification.php
    expression: response.status == 200 && response.body.bcontains(b'<body id=theIdentificationPage>') && response.body.bcontains(b'piwigo.org">Piwigo</a>')
  r1:
    request:
      method: GET
      path: /
    expression: response.status == 200 && (response.body.bcontains(b'piwigo.org">Piwigo</a>') || response.body.bcontains(b'piwigo.org">Piwigo</a>'))
expression: r0() || r1()
```

独立文件：[`pocs/2025/2025_piwigo-detect-piwigo-detect.yaml`](../../pocs/2025/2025_piwigo-detect-piwigo-detect.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/piwigo-detect.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/technologies/piwigo-detect.yaml
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/exposed-panels/piwigo-panel.yaml
- https://piwigo.org/
- https://github.com/Piwigo/piwigo-tag-recognition
- https://doc.piwigo.org/tags-in-piwigo/tag-recognition-plugin-piwigo
- https://piwigo.org/ext/
- https://piwigo.com/blog/2025/05/21/piwigo-ai-artificial-intelligence-is-coming-to-piwigo/
