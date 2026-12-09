---
title: 'plesk-obsidian-login: Plesk Obsidian Login Panel - Detect'
cve: ''
severity: 低危
type: ''
vendor: ''
product: plesk obsidian login
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/plesk-obsidian-login.yaml
biupoc_url: https://poc.biu.life/ti/3A86CQxEpqDYq4cGkRB-n3FEd-94zjfpPVgxwK3XbkU5FXa0z98GjesNrEcoOlQ2OtjAapqvqRWxli3Mx5t3ors7hcv20xQ
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/plesk-obsidian-login.yaml
- https://s4e.io/tools/plesk-obsidian-panel-detection-scanner
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/exposed-panels/plesk-obsidian-login.yaml
- https://docs.plesk.com/en-US/obsidian/customer-guide/quick-start-with-plesk/log-in-to-plesk.77963/
- https://docs.plesk.com/en-US/obsidian/administrator-guide/about-plesk/logging-in-to-plesk-for-the-first-time.74769/
---

# plesk-obsidian-login: Plesk Obsidian Login Panel - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3A86CQxEpqDYq4cGkRB-n3FEd-94zjfpPVgxwK3XbkU5FXa0z98GjesNrEcoOlQ2OtjAapqvqRWxli3Mx5t3ors7hcv20xQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：plesk obsidian login
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Plesk Obsidian login panel was detected.shodan:- http.html:"Plesk Obsidian"- http.html:"plesk obsidian"- http.title:"plesk obsidian"fofa:- body="plesk obsidian"- title="plesk obsidian"google: intitle:"plesk obsidian"

## PoC

```yaml
id: plesk-obsidian-login

info:
  name: Plesk Obsidian Login Panel - Detect
  author: dhiyaneshDK,daffainfo
  severity: info
  description: |-
    Plesk Obsidian login panel was detected.
    shodan:
      - http.html:"Plesk Obsidian"
      - http.html:"plesk obsidian"
      - http.title:"plesk obsidian"
    fofa:
      - body="plesk obsidian"
      - title="plesk obsidian"
    google: intitle:"plesk obsidian"
  tags: panel,plesk,login,edb
  created: 2025/06/16

rules:
  r0:
    request:
      method: GET
      path: /login_up.php
    expression: |
      response.status == 200 && 
      "<title>Plesk Obsidian [0-9]{1,2}\\.[0-9]{1,2}\\.[0-9]{1,2}</title>".bmatches(response.body)
    extractors:
      - type: regex
        extractor:
          ext1: '"<title>Plesk Obsidian (?P<Obsidian>[0-9]{1,2}\\.[0-9]{1,2}\\.[0-9]{1,2})</title>".bsubmatch(response.body)'
          Plesk-Obsidian: ext1["Obsidian"]
expression: r0()
```

独立文件：[`pocs/2025/2025_plesk-obsidian-login-plesk-obsidian-login-panel-detect.yaml`](../../pocs/2025/2025_plesk-obsidian-login-plesk-obsidian-login-panel-detect.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/plesk-obsidian-login.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/plesk-obsidian-login.yaml
- https://s4e.io/tools/plesk-obsidian-panel-detection-scanner
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/exposed-panels/plesk-obsidian-login.yaml
- https://docs.plesk.com/en-US/obsidian/customer-guide/quick-start-with-plesk/log-in-to-plesk.77963/
- https://docs.plesk.com/en-US/obsidian/administrator-guide/about-plesk/logging-in-to-plesk-for-the-first-time.74769/
