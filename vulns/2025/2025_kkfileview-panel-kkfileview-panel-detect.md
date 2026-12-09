---
title: 'kkfileview-panel: kkFileView Panel - Detect'
cve: ''
severity: 低危
type: ''
vendor: kkfileview
product: kkfileviewpanel
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/kkfileview-panel.yaml
biupoc_url: https://poc.biu.life/ti/QJBUegFmvAVfpJij7QpmyiWhiuzfPXKQ7XQoz0J0aqsS9hEaO3nZnzuAKS8fn-bMG3zrY3cdh4aKlmQyixg
references:
- https://s4e.io/tools/kkfileview-panel-detection-scanner
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/exposed-panels/kkfileview-panel.yaml
- https://github.com/kekingcn/kkFileView
- https://github.com/kekingcn/kkFileView/blob/master/README.md
- https://medium.com/@ekmgoorloutz26085/critical-rce-in-kkfileview-exploiting-a-zip-slip-vulnerability-aa55cd901f48
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/cves/2021/CVE-2021-43734.yaml
- https://github.com/kekingcn/kkFileView/releases
- https://github.com/varzhang/There-is-a-vulnerability-in-kkFileView/blob/main/README.md
- https://github.com/kekingcn/kkFileView/issues/411
- https://github.com/kekingcn/kkFileView/issues/304
---

# kkfileview-panel: kkFileView Panel - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/QJBUegFmvAVfpJij7QpmyiWhiuzfPXKQ7XQoz0J0aqsS9hEaO3nZnzuAKS8fn-bMG3zrY3cdh4aKlmQyixg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：kkfileviewpanel
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

kkFileView panel was detected.

## PoC

```yaml
id: kkfileview-panel

info:
  name: kkFileView Panel - Detect
  author: arafatansari
  severity: info
  description: |-
    kkFileView panel was detected.
  tags: panel,kkfileview
  created: 2024/01/05

rules:
  r0:
    request:
      method: GET
      path: /index
    expression: response.status == 200 && response.body.ibcontains(b'<title>kkFileView演示首页</title>')
expression: r0()
```

独立文件：[`pocs/2025/2025_kkfileview-panel-kkfileview-panel-detect.yaml`](../../pocs/2025/2025_kkfileview-panel-kkfileview-panel-detect.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/kkfileview-panel.yaml
- https://s4e.io/tools/kkfileview-panel-detection-scanner
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/exposed-panels/kkfileview-panel.yaml
- https://github.com/kekingcn/kkFileView
- https://github.com/kekingcn/kkFileView/blob/master/README.md
- https://medium.com/@ekmgoorloutz26085/critical-rce-in-kkfileview-exploiting-a-zip-slip-vulnerability-aa55cd901f48
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/cves/2021/CVE-2021-43734.yaml
- https://github.com/kekingcn/kkFileView/releases
- https://github.com/varzhang/There-is-a-vulnerability-in-kkFileView/blob/main/README.md
- https://github.com/kekingcn/kkFileView/issues/411
- https://github.com/kekingcn/kkFileView/issues/304
