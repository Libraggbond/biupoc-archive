---
title: 'hiveserver-unauth: HiveServer 未授权访问'
cve: ''
severity: 高危
type: ''
vendor: ''
product: HiveServer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/vulnerability/hiveserver-unauth.yaml
biupoc_url: https://poc.biu.life/ti/kbQqchLFF4B5gOG102gOHOca-SToB2yU3fWCi02CpSqZEQ6lZTtK5Mc_zFIdckGJ4Hj4xUr5egmuLylFlYPjh5Jd
references:
- https://hive.apache.org/docs/latest/admin/setting-up-hiveserver2/
- https://docs.cloudera.com/cdp-private-cloud-base/7.1.8/securing-hive/hive_securing_hive.pdf
- https://app.opencve.io/cve/?product=hive&vendor=apache
- https://hive.apache.org/docs/latest/language/languagemanual-authorization/
- https://nvd.nist.gov/vuln/detail/CVE-2025-62728
- https://blog.51cto.com/u_16213415/10864046
- https://stackoverflow.com/questions/42528307/hive-impersonation-not-working-with-custom-authenticator-provider
- https://hive.apache.org/docs/latest/language/sql-standard-based-hive-authorization/
---

# hiveserver-unauth: HiveServer 未授权访问

> 数据来源：[BiuPoC](https://poc.biu.life/ti/kbQqchLFF4B5gOG102gOHOca-SToB2yU3fWCi02CpSqZEQ6lZTtK5Mc_zFIdckGJ4Hj4xUr5egmuLylFlYPjh5Jd) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：HiveServer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

HiveServer 未授权访问fofa: app="HiveServer"

## PoC

```yaml
id: hiveserver-unauth

info:
  name: HiveServer 未授权访问
  author: zan8in
  severity: high
  verified: false
  description: |-
    HiveServer 未授权访问
    fofa: app="HiveServer"
  tags: hiveserver,unauth
  created: 2024/01/07

rules:
  r0:
    request:
      method: GET
      path: /
      follow_redirects: true
    expression: response.status == 200 && response.body.bcontains(b'HiveServer') && response.body.bcontains(b'Active Sessions')
expression: r0()
```

独立文件：[`pocs/2025/2025_hiveserver-unauth-hiveserver-未授权访问.yaml`](../../pocs/2025/2025_hiveserver-unauth-hiveserver-未授权访问.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/vulnerability/hiveserver-unauth.yaml
- https://hive.apache.org/docs/latest/admin/setting-up-hiveserver2/
- https://docs.cloudera.com/cdp-private-cloud-base/7.1.8/securing-hive/hive_securing_hive.pdf
- https://app.opencve.io/cve/?product=hive&vendor=apache
- https://hive.apache.org/docs/latest/language/languagemanual-authorization/
- https://nvd.nist.gov/vuln/detail/CVE-2025-62728
- https://blog.51cto.com/u_16213415/10864046
- https://stackoverflow.com/questions/42528307/hive-impersonation-not-working-with-custom-authenticator-provider
- https://hive.apache.org/docs/latest/language/sql-standard-based-hive-authorization/
