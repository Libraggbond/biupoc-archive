---
title: 'nacos-jraftserver-deserialization-rce: Nacos Jraft 远程代码执行 RCE'
cve: ''
severity: 高危
type: ''
vendor: nacos
product: Nacos Jraft
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/vulnerability/nacos-jraftserver-deserialization-rce.yaml
biupoc_url: https://poc.biu.life/ti/rDRh3pgJiILGZLTq1ollHRj3bLgCWHiqgorI3H6NJmgSoHxV1XeRRSx6vc6niS9VLu7HpDHXnFCi6vZ1KGY5IsN6WxFRQqdH8Kt7xy37lSBLiMm9UpwY_EI7eQL-
references:
- https://github.com/c0olw/NacosRce
- https://stack.chaitin.com/techblog/detail/106
- https://y4er.com/posts/nacos-hessian-rce/
- https://cn-sec.com/archives/1803464.html
- https://help.aliyun.com/zh/mse/product-overview/nacos-security-risk-description-risk-description-of-deserialization-vulnerability-of
- https://github.com/UltimateSec/ultimaste-nuclei-templates/blob/main/nacos/nacos-jraftserver-deserialization-rce.yaml
- https://github.com/qi4L/QVD-2023-13065
- http://www.bmth666.cn/2023/06/14/Nacos-Jraft-Hessian%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96RCE%E5%88%86%E6%9E%90/index.html
- https://www.huaweicloud.com/notice/2022/20230608173822178.html
- https://exp10it.io/posts/nacos-jraft-hessian-deserialization-rce-analysis/
---

# nacos-jraftserver-deserialization-rce: Nacos Jraft 远程代码执行 RCE

> 数据来源：[BiuPoC](https://poc.biu.life/ti/rDRh3pgJiILGZLTq1ollHRj3bLgCWHiqgorI3H6NJmgSoHxV1XeRRSx6vc6niS9VLu7HpDHXnFCi6vZ1KGY5IsN6WxFRQqdH8Kt7xy37lSBLiMm9UpwY_EI7eQL-) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Nacos Jraft
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Nacos默认的7848端口是用于Nacos集群间Raft协议的通信，该端口的服务在处理部分Jraft请求时会使用Hessian进行反序列化fofa: "nacos cluster"

## PoC

```yaml
id: nacos-jraftserver-deserialization-rce

info:
  name: Nacos Jraft 远程代码执行 RCE
  author: zan8in
  severity: critical
  verified: true
  description: |-
    Nacos默认的7848端口是用于Nacos集群间Raft协议的通信，该端口的服务在处理部分Jraft请求时会使用Hessian进行反序列化
    fofa: "nacos cluster"
  tags: nacos,cluster,rce
  created: 2023/07/27

rules:
  r0:
    request:
      method: GET
      path: /nacos/v1/console/server/state
    expression: |
      response.status == 200 && response.body.bcontains(b'"standalone_mode":"cluster"') && "\"version\":\"2\\..*?\"".bmatches(response.body)
    extractors:
      - type: regex
        extractor:
          search: '"\"version\":\"(?P<nacos>.*?)\"".bsubmatch(response.body)'
          nacos: search["nacos"]
  r1:
    request:
      method: GET
      path: /nacos/v1/console/server/state
    expression: |
      (versionCompare(string(nacos),">=","1.4.0") && versionCompare(string(nacos),"<","1.4.6")) ||
      (versionCompare(string(nacos),">=","2.0.0") && versionCompare(string(nacos),"<","2.2.3"))
    stop_if_match: true

  r2:
    request:
      method: GET
      path: /v1/console/server/state
    expression: |
      response.status == 200 && response.body.bcontains(b'"standalone_mode":"cluster"') && "\"version\":\"2\\..*?\"".bmatches(response.body)
    extractors:
      - type: regex
        extractor:
          search: '"\"version\":\"(?P<nacos2>.*?)\"".bsubmatch(response.body)'
          nacos2: search["nacos2"]
  r3:
    request:
      method: GET
      path: /v1/console/server/state
    expression: |
      (versionCompare(string(nacos2),">=","1.4.0") && versionCompare(string(nacos2),"<","1.4.6")) ||
      (versionCompare(string(nacos2),">=","2.0.0") && versionCompare(string(nacos2),"<","2.2.3"))
expression: (r0() && r1()) || (r2() && r3())
```

独立文件：[`pocs/2025/2025_nacos-jraftserver-deserialization-rce-nacos-jraft-远程代码执行-rce.yaml`](../../pocs/2025/2025_nacos-jraftserver-deserialization-rce-nacos-jraft-远程代码执行-rce.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/vulnerability/nacos-jraftserver-deserialization-rce.yaml
- https://github.com/c0olw/NacosRce
- https://stack.chaitin.com/techblog/detail/106
- https://y4er.com/posts/nacos-hessian-rce/
- https://cn-sec.com/archives/1803464.html
- https://help.aliyun.com/zh/mse/product-overview/nacos-security-risk-description-risk-description-of-deserialization-vulnerability-of
- https://github.com/UltimateSec/ultimaste-nuclei-templates/blob/main/nacos/nacos-jraftserver-deserialization-rce.yaml
- https://github.com/qi4L/QVD-2023-13065
- http://www.bmth666.cn/2023/06/14/Nacos-Jraft-Hessian%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96RCE%E5%88%86%E6%9E%90/index.html
- https://www.huaweicloud.com/notice/2022/20230608173822178.html
- https://exp10it.io/posts/nacos-jraft-hessian-deserialization-rce-analysis/
