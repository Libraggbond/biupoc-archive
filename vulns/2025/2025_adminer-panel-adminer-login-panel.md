---
title: 'adminer-panel: Adminer Login Panel'
cve: ''
severity: 低危
type: ''
vendor: adminer
product: Adminer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/adminer-panel.yaml
biupoc_url: https://poc.biu.life/ti/EX9RFIhvpIUq5X8WlYCtKKn6IvFcTNnKNz20AgVH6Dkm8lEee3-iI0Zi6ANZtJVr3_l8
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/adminer-panel.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/adminer-panel-detect.yaml
- https://github.com/SumedhDawadi/Custom-Nuclei-Template/blob/master/adminer-panel.yaml
- https://www.adminer.org/
- https://github.com/vrana/adminer
- https://hub.docker.com/_/adminer/
- https://www.adminer.org/en/plugins/
- https://github.com/Roy-Orbison/adminer-login-external
---

# adminer-panel: Adminer Login Panel

> 数据来源：[BiuPoC](https://poc.biu.life/ti/EX9RFIhvpIUq5X8WlYCtKKn6IvFcTNnKNz20AgVH6Dkm8lEee3-iI0Zi6ANZtJVr3_l8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Adminer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

An Adminer login panel was detected.fofa: app="Adminer"

## PoC

```yaml
id: adminer-panel

info:
  name: Adminer Login Panel
  author: random_robbie,meme-lord
  severity: info
  verified: true
  description: |-
    An Adminer login panel was detected.
    fofa: app="Adminer"
  reference:
    - https://blog.sorcery.ie/posts/adminer/
  tags: adminer,panel
  created: 2023/06/17

rules:
  r0:
    request:
      method: GET
      path: /adminer.php
      headers:
        Accept-Language: en-US,en;q=0.5
    expression: response.status == 200 && response.body.bcontains(b'Login - Adminer') && "<span class=\"version\">([0-9.]+)".bmatches(response.body)
  r1:
    request:
      method: GET
      path: /_adminer.php
      headers:
        Accept-Language: en-US,en;q=0.5
    expression: response.status == 200 && response.body.bcontains(b'Login - Adminer') && "<span class=\"version\">([0-9.]+)".bmatches(response.body)
  r2:
    request:
      method: GET
      path: /adminer/
      headers:
        Accept-Language: en-US,en;q=0.5
    expression: response.status == 200 && response.body.bcontains(b'Login - Adminer') && "<span class=\"version\">([0-9.]+)".bmatches(response.body)
  r3:
    request:
      method: GET
      path: /editor.php
      headers:
        Accept-Language: en-US,en;q=0.5
    expression: response.status == 200 && response.body.bcontains(b'Login - Adminer') && "<span class=\"version\">([0-9.]+)".bmatches(response.body)
  r4:
    request:
      method: GET
      path: /mysql.php
      headers:
        Accept-Language: en-US,en;q=0.5
    expression: response.status == 200 && response.body.bcontains(b'Login - Adminer') && "<span class=\"version\">([0-9.]+)".bmatches(response.body)
  r5:
    request:
      method: GET
      path: /sql.php
      headers:
        Accept-Language: en-US,en;q=0.5
    expression: response.status == 200 && response.body.bcontains(b'Login - Adminer') && "<span class=\"version\">([0-9.]+)".bmatches(response.body)
  r6:
    request:
      method: GET
      path: /wp-content/plugins/adminer/adminer.php
      headers:
        Accept-Language: en-US,en;q=0.5
    expression: response.status == 200 && response.body.bcontains(b'Login - Adminer') && "<span class=\"version\">([0-9.]+)".bmatches(response.body)
expression: r0() || r1() || r2() || r3() || r4() || r5() || r6()
```

独立文件：[`pocs/2025/2025_adminer-panel-adminer-login-panel.yaml`](../../pocs/2025/2025_adminer-panel-adminer-login-panel.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/adminer-panel.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/adminer-panel.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/adminer-panel-detect.yaml
- https://github.com/SumedhDawadi/Custom-Nuclei-Template/blob/master/adminer-panel.yaml
- https://www.adminer.org/
- https://github.com/vrana/adminer
- https://hub.docker.com/_/adminer/
- https://www.adminer.org/en/plugins/
- https://github.com/Roy-Orbison/adminer-login-external
