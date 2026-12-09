---
title: 'apisix-panel: Apache APISIX Login Panel'
cve: ''
severity: 低危
type: ''
vendor: apache
product: apisixpanel
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/apisix-panel.yaml
biupoc_url: https://poc.biu.life/ti/NN4n8foHuXWFcdaEj4fvEkYGUKnjz17NnELpih71JkJATgYIdu_Ew49RPxzoxuNBUkQGFrDLmbL3CD-5hA
references:
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/exposed-panels/apache/apache-apisix-panel.yaml
- https://github.com/apache/apisix-dashboard
- https://apisix.apache.org/docs/apisix/dashboard/
- https://s4e.io/tools/apache-apisix-panel-detection-scanner
- https://apisix.apache.org/blog/2023/01/02/accessing_apisix-dashboard_from_everywhere_with_keycloak_authentication/
- https://www.tenable.com/plugins/was/114500
---

# apisix-panel: Apache APISIX Login Panel

> 数据来源：[BiuPoC](https://poc.biu.life/ti/NN4n8foHuXWFcdaEj4fvEkYGUKnjz17NnELpih71JkJATgYIdu_Ew49RPxzoxuNBUkQGFrDLmbL3CD-5hA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：apisixpanel
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

An Apache APISIX login panel was detected.fofa: title="Apache APISIX Dashboard"

## PoC

```yaml
id: apisix-panel

info:
  name: Apache APISIX Login Panel
  author: pikpikcu
  severity: info
  verified: true
  description: |-
    An Apache APISIX login panel was detected.
    fofa: title="Apache APISIX Dashboard"
  tags: apisix,panel
  created: 2023/06/17

rules:
  r0:
    request:
      method: GET
      path: /user/login?redirect=%2F
    expression: |
      response.status == 200 && response.body.bcontains(b'<title>Apache APISIX Dashboard</title>')
expression: r0()
```

独立文件：[`pocs/2025/2025_apisix-panel-apache-apisix-login-panel.yaml`](../../pocs/2025/2025_apisix-panel-apache-apisix-login-panel.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/apisix-panel.yaml
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/exposed-panels/apache/apache-apisix-panel.yaml
- https://github.com/apache/apisix-dashboard
- https://apisix.apache.org/docs/apisix/dashboard/
- https://s4e.io/tools/apache-apisix-panel-detection-scanner
- https://apisix.apache.org/blog/2023/01/02/accessing_apisix-dashboard_from_everywhere_with_keycloak_authentication/
- https://www.tenable.com/plugins/was/114500
