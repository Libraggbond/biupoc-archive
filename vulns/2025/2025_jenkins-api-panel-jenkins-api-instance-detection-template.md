---
title: 'jenkins-api-panel: Jenkins API Instance Detection Template'
cve: ''
severity: 低危
type: ''
vendor: jenkins
product: jenkins-api-panel
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/jenkins-api-panel.yaml
biupoc_url: https://poc.biu.life/ti/2wphX4ChK-0eeUn4aPPvsw5rsxjBe42Q8ZGDgOuUlQ8d9PRYzha-fe5li2iQxcKwm054suxmY76H3tyVe4NGqNQz7elzqE2IeJHjK1RG
references:
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/exposed-panels/jenkins-api-panel.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/jenkins-api-panel.yaml
---

# jenkins-api-panel: Jenkins API Instance Detection Template

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2wphX4ChK-0eeUn4aPPvsw5rsxjBe42Q8ZGDgOuUlQ8d9PRYzha-fe5li2iQxcKwm054suxmY76H3tyVe4NGqNQz7elzqE2IeJHjK1RG) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：jenkins-api-panel
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Try to detect the presence of a Jenkins API instance via the API default XML endpoint

## PoC

```yaml
id: jenkins-api-panel

info:
  name: Jenkins API Instance Detection Template
  author: righettod
  severity: info
  verified: true
  description: |-
    Try to detect the presence of a Jenkins API instance via the API default XML endpoint
  tags: jenkins,api,panel,default,admin,credentials
  created: 2023/06/17

rules:
  r0:
    request:
      method: GET
      path: /api/xml
    expression: response.status == 200 && response.body.bcontains(b"hudson.model.Hudson")
expression: r0()
```

独立文件：[`pocs/2025/2025_jenkins-api-panel-jenkins-api-instance-detection-template.yaml`](../../pocs/2025/2025_jenkins-api-panel-jenkins-api-instance-detection-template.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/jenkins-api-panel.yaml
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/exposed-panels/jenkins-api-panel.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/jenkins-api-panel.yaml
