---
title: 'spark-webui-unauth: Spark WebUI Unauthenticated'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Spark WebUI
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/unauthorized/spark-webui-unauth.yaml
biupoc_url: https://poc.biu.life/ti/OJFurB-yWYGK4DYjo7SF5fO5TSy3dZi3DxVce9IkkbFoZslewFCGa3QqFbM4i84KQU7NHm9v0zfPihncJz7J8dM
references:
- https://www.invicti.com/web-application-vulnerabilities/apache-spark-web-ui-unauthorized-access-vulnerability
- https://www.acunetix.com/vulnerabilities/web/apache-spark-web-ui-unauthorized-access-vulnerability/
- https://spark.apache.org/docs/3.5.6/security.html
- https://spark.apache.org/docs/latest/security.html
- https://stackoverflow.com/questions/47593301/how-to-enable-spark-ui-security
- https://community.cloudera.com/t5/Support-Questions/How-to-set-up-authentication-for-spark-history-server/m-p/350671
- https://medium.com/@yogenderpurohit20/how-to-enable-authentication-in-apache-spark-web-ui-d0b26149651a
- https://github.com/OKDP/okdp-spark-auth-filter
- https://s4e.io/tools/apache-spark-unauthorized-admin-access
- https://pentest-tools.com/vulnerabilities-exploits/apache-spark-application-ui-exposed_27199
---

# spark-webui-unauth: Spark WebUI Unauthenticated

> 数据来源：[BiuPoC](https://poc.biu.life/ti/OJFurB-yWYGK4DYjo7SF5fO5TSy3dZi3DxVce9IkkbFoZslewFCGa3QqFbM4i84KQU7NHm9v0zfPihncJz7J8dM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Spark WebUI
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Apache Spark WebUI Unauthenticated

## PoC

```yaml
id: spark-webui-unauth
info:
  name: Spark WebUI Unauthenticated
  author: princechaddha
  severity: medium
  verified: false
  reference:
    - https://github.com/vulhub/vulhub/tree/master/spark/unacc
    - https://www.secpod.com/blog/unauthenticated-access-to-apache-spark-web-ui/
  description: |-
    Apache Spark WebUI Unauthenticated
  tags: spark,webui,unauth
  created: 2023/07/07

rules:
  r0:
    request:
      method: GET
      path: /
    expression: response.status == 200 && response.body.bcontains(b"<title>Spark Master at spark://") && response.body.bcontains(b"<strong>URL:</strong>")
expression: r0()
```

独立文件：[`pocs/2025/2025_spark-webui-unauth-spark-webui-unauthenticated.yaml`](../../pocs/2025/2025_spark-webui-unauth-spark-webui-unauthenticated.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/unauthorized/spark-webui-unauth.yaml
- https://www.invicti.com/web-application-vulnerabilities/apache-spark-web-ui-unauthorized-access-vulnerability
- https://www.acunetix.com/vulnerabilities/web/apache-spark-web-ui-unauthorized-access-vulnerability/
- https://spark.apache.org/docs/3.5.6/security.html
- https://spark.apache.org/docs/latest/security.html
- https://stackoverflow.com/questions/47593301/how-to-enable-spark-ui-security
- https://community.cloudera.com/t5/Support-Questions/How-to-set-up-authentication-for-spark-history-server/m-p/350671
- https://medium.com/@yogenderpurohit20/how-to-enable-authentication-in-apache-spark-web-ui-d0b26149651a
- https://github.com/OKDP/okdp-spark-auth-filter
- https://s4e.io/tools/apache-spark-unauthorized-admin-access
- https://pentest-tools.com/vulnerabilities-exploits/apache-spark-application-ui-exposed_27199
