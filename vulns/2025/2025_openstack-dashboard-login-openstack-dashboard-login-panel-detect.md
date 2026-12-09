---
title: 'openstack-dashboard-login: OpenStack Dashboard Login Panel - Detect'
cve: ''
severity: 低危
type: ''
vendor: ''
product: openstack dashboard login
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/openstack-dashboard-login.yaml
biupoc_url: https://poc.biu.life/ti/dzmWAyFBQlK6qTc2bYfgbyTd1yMl_T6ta6zdv1W8GWPb13-OEecz4P43e9zefnHJMtYkCX74Fr6cKtsK1Hwdy92XNrVMI3xy-zaz-T3ldA
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/open-stack-dashboard-login.yaml
- https://github.com/projectdiscovery/nuclei-templates/issues/1367
- https://www.scribd.com/document/750003702/nykaa
---

# openstack-dashboard-login: OpenStack Dashboard Login Panel - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/dzmWAyFBQlK6qTc2bYfgbyTd1yMl_T6ta6zdv1W8GWPb13-OEecz4P43e9zefnHJMtYkCX74Fr6cKtsK1Hwdy92XNrVMI3xy-zaz-T3ldA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：openstack dashboard login
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

OpenStack Dashboard login panel was detected.

## PoC

```yaml
id: openstack-dashboard-login

info:
  name: OpenStack Dashboard Login Panel - Detect
  author: dhiyaneshDK,hackergautam
  severity: info
  verified: true
  description: |-
    OpenStack Dashboard login panel was detected.
  reference:
    - https://www.exploit-db.com/ghdb/6464
  tags: panel,openstack,edb
  created: 2023/11/30

rules:
  r0:
    request:
      method: GET
      path: /dashboard/auth/login/
    expression: response.status == 200 && response.body.ibcontains(b'<title>Login - OpenStack Dashboard</title>')
  r1:
    request:
      method: GET
      path: /horizon/auth/login/?next=/horizon/
    expression: response.status == 200 && response.body.ibcontains(b'<title>Login - OpenStack Dashboard</title>')
expression: r0() || r1()
```

独立文件：[`pocs/2025/2025_openstack-dashboard-login-openstack-dashboard-login-panel-detect.yaml`](../../pocs/2025/2025_openstack-dashboard-login-openstack-dashboard-login-panel-detect.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/openstack-dashboard-login.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/open-stack-dashboard-login.yaml
- https://github.com/projectdiscovery/nuclei-templates/issues/1367
- https://www.scribd.com/document/750003702/nykaa
