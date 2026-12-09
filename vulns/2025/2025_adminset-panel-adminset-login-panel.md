---
title: 'adminset-panel: Adminset Login Panel'
cve: ''
severity: 低危
type: ''
vendor: ''
product: adminset
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/adminset-panel.yaml
biupoc_url: https://poc.biu.life/ti/-eW2h8GLnpq1YgsTdvfkbvEiBIzRL4JJ6J_O1ijGqG84CiIZZnzh0RG3Go9WAEc1vqj9JQ
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/adminset-panel.yaml
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/adminset-panel.yaml
- https://github.com/SumedhDawadi/Custom-Nuclei-Template/blob/main/adminset-panel.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v8.8.1
---

# adminset-panel: Adminset Login Panel

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-eW2h8GLnpq1YgsTdvfkbvEiBIzRL4JJ6J_O1ijGqG84CiIZZnzh0RG3Go9WAEc1vqj9JQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：adminset
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

An Adminset login panel was detected.fofa: app="AdminSet"

## PoC

```yaml
id: adminset-panel

info:
  name: Adminset Login Panel
  author: ffffffff0x
  severity: info
  verified: true
  description: |-
    An Adminset login panel was detected.
    fofa: app="AdminSet"
  reference:
    - https://github.com/guhongze/adminset/
  tags: adminset,panel
  created: 2023/06/17

rules:
  r0:
    request:
      method: GET
      path: /
      follow_redirects: true
    expression: response.status == 200 && response.body.ibcontains(b'<title>AdminSet Login</title>')
expression: r0()
```

独立文件：[`pocs/2025/2025_adminset-panel-adminset-login-panel.yaml`](../../pocs/2025/2025_adminset-panel-adminset-login-panel.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/adminset-panel.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/adminset-panel.yaml
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/adminset-panel.yaml
- https://github.com/SumedhDawadi/Custom-Nuclei-Template/blob/main/adminset-panel.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v8.8.1
