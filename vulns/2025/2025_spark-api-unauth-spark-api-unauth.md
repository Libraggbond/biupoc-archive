---
title: 'spark-api-unauth: spark Api Unauth'
cve: ''
severity: 高危
type: ''
vendor: ''
product: spark-api
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/unauthorized/spark-api-unauth.yaml
biupoc_url: https://poc.biu.life/ti/pvpCaUuL7PiPC9Zk_lPdqIApLhwRr4O8cXvUD05lFAp9MakEQ4PDaHXxhwt8vWmuagJsUQ
references:
- https://github.com/vulhub/vulhub/blob/master/spark/unacc/README.md
- https://www.invicti.com/web-application-vulnerabilities/apache-spark-master-unauthorized-access-vulnerability
- https://www.exploit-db.com/exploits/45925
- https://github.com/zhibx/fscan-Intranet
- https://cve.imfht.com/poc_detail/96d4aa5317a5d2e583629133ae71ade47ca5cf54
- https://www.ddosi.org/afrog/
- https://cn-sec.com/archives/1325701.html
- https://gitextract.com/qi4L/qscan
- https://spark.apache.org/docs/latest/security.html
- https://www.invicti.com/web-application-vulnerabilities/apache-spark-web-ui-unauthorized-access-vulnerability
---

# spark-api-unauth: spark Api Unauth

> 数据来源：[BiuPoC](https://poc.biu.life/ti/pvpCaUuL7PiPC9Zk_lPdqIApLhwRr4O8cXvUD05lFAp9MakEQ4PDaHXxhwt8vWmuagJsUQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：spark-api
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

spark Api Unauth

## PoC

```yaml
id: spark-api-unauth

info:
  name: spark Api Unauth
  author: betta
  severity: high
  verified: false
  description: |-
    spark Api Unauth
  tags: spark,api,unauth
  created: 2023/07/07

rules:
  r0:
    request:
      method: GET
      path: /v1/submissions
    expression: response.status == 400 && response.body.bcontains(b"Missing an action") && response.body.bcontains(b"serverSparkVersion")
expression: r0()
```

独立文件：[`pocs/2025/2025_spark-api-unauth-spark-api-unauth.yaml`](../../pocs/2025/2025_spark-api-unauth-spark-api-unauth.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/unauthorized/spark-api-unauth.yaml
- https://github.com/vulhub/vulhub/blob/master/spark/unacc/README.md
- https://www.invicti.com/web-application-vulnerabilities/apache-spark-master-unauthorized-access-vulnerability
- https://www.exploit-db.com/exploits/45925
- https://github.com/zhibx/fscan-Intranet
- https://cve.imfht.com/poc_detail/96d4aa5317a5d2e583629133ae71ade47ca5cf54
- https://www.ddosi.org/afrog/
- https://cn-sec.com/archives/1325701.html
- https://gitextract.com/qi4L/qscan
- https://spark.apache.org/docs/latest/security.html
- https://www.invicti.com/web-application-vulnerabilities/apache-spark-web-ui-unauthorized-access-vulnerability
