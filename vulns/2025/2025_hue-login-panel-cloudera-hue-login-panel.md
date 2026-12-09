---
title: 'hue-login-panel: Cloudera Hue Login Panel'
cve: ''
severity: 低危
type: ''
vendor: ''
product: Cloudera Hue Login Panel
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/hue-login-panel.yaml
biupoc_url: https://poc.biu.life/ti/u6jRLWuNa2zTzJrfPpSyKFnGsj09PNXzDZjWcJhLKupz-bmpNBaBWKvamseMxxFm6aYzmxGwl0c5qO6x
references:
- https://www.ddosi.org/afrog/
- https://docs.cloudera.com/runtime/7.3.1/securing-hue/topics/hue-user-authentication.html
- https://docs.cloudera.com/runtime/7.3.1/securing-hue/topics/hue-users-groups.html
- https://community.cloudera.com/t5/Support-Questions/HUE-LDAP-Integration-Login-failure-for-some-users/m-p/159425
- https://docs.oracle.com/en/cloud/paas/big-data-cloud/csbdi/access-cloudera-hue-manage-hadoop-data-and-services.html
- https://docs.cloudera.com/runtime/7.3.1/securing-hue/topics/hue-authenticate-users-with-ldap.html
- https://stackoverflow.com/questions/32422815/cloudera-hue-web-ui-default-password
- https://github.com/cloudera/hue/blob/master/desktop/conf.dist/hue.ini
- https://docs.cloudera.com/runtime/7.3.1/hue-introduction/topics/hue-introduction.html
- https://gethue.com/
---

# hue-login-panel: Cloudera Hue Login Panel

> 数据来源：[BiuPoC](https://poc.biu.life/ti/u6jRLWuNa2zTzJrfPpSyKFnGsj09PNXzDZjWcJhLKupz-bmpNBaBWKvamseMxxFm6aYzmxGwl0c5qO6x) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Cloudera Hue Login Panel
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Cloudera Hue default admin credentials were discovered.default admin login: admin/admin hue/hue hadoop/hadoop cloudera/clouderafofa: title="Hue - 欢迎使用 Hue"

## PoC

```yaml
id: hue-login-panel

info:
  name: Cloudera Hue Login Panel
  author: For3stCo1d
  severity: info
  verified: true
  description: |-
    Cloudera Hue default admin credentials were discovered. 
    default admin login: admin/admin   hue/hue  hadoop/hadoop   cloudera/cloudera
    fofa: title="Hue - 欢迎使用 Hue"
  reference:
    - https://github.com/cloudera/hue
  tags: hue,login,panel,default,admin,credentials
  created: 2023/06/17

rules:
  r0:
    request:
      method: GET
      path: /hue/accounts/login?next=/
    expression: response.status == 200 && response.body.ibcontains(b'welcome to hue')
expression: r0()
```

独立文件：[`pocs/2025/2025_hue-login-panel-cloudera-hue-login-panel.yaml`](../../pocs/2025/2025_hue-login-panel-cloudera-hue-login-panel.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/hue-login-panel.yaml
- https://www.ddosi.org/afrog/
- https://docs.cloudera.com/runtime/7.3.1/securing-hue/topics/hue-user-authentication.html
- https://docs.cloudera.com/runtime/7.3.1/securing-hue/topics/hue-users-groups.html
- https://community.cloudera.com/t5/Support-Questions/HUE-LDAP-Integration-Login-failure-for-some-users/m-p/159425
- https://docs.oracle.com/en/cloud/paas/big-data-cloud/csbdi/access-cloudera-hue-manage-hadoop-data-and-services.html
- https://docs.cloudera.com/runtime/7.3.1/securing-hue/topics/hue-authenticate-users-with-ldap.html
- https://stackoverflow.com/questions/32422815/cloudera-hue-web-ui-default-password
- https://github.com/cloudera/hue/blob/master/desktop/conf.dist/hue.ini
- https://docs.cloudera.com/runtime/7.3.1/hue-introduction/topics/hue-introduction.html
- https://gethue.com/
