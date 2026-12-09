---
title: 'rainbond-detect: Rainbond 云原生管理平台'
cve: ''
severity: 低危
type: ''
vendor: ''
product: Rainbond云原生管理平台
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/rainbond-detect.yaml
biupoc_url: https://poc.biu.life/ti/-mpVQz8P92-OfoEANS7ajae28YaaTPNw6u2W0M8SD16vP3nK8KqW2-qY_6ldGP1KlqFYZpESg04JB04rzB5qMqxJ6c8
references:
- https://www.rainbond.com/
- https://github.com/goodrain/rainbond
- https://v5.6-docs.rainbond.com/
- https://www.rainbond.io/
- https://v5.7-docs.rainbond.com/en/
- https://gitee.com/rainbond/Rainbond
- https://www.goodrain.com/rainbond/
- https://zhuanlan.zhihu.com/p/547243812
- https://blog.csdn.net/zfw_666666/article/details/126136178
- https://hub.rainbond.com
---

# rainbond-detect: Rainbond 云原生管理平台

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-mpVQz8P92-OfoEANS7ajae28YaaTPNw6u2W0M8SD16vP3nK8KqW2-qY_6ldGP1KlqFYZpESg04JB04rzB5qMqxJ6c8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Rainbond云原生管理平台
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Rainbond 是一个云原生应用管理平台，使用简单，不需要懂容器、Kubernetes和底层复杂技术，支持管理多个Kubernetes集群，和管理企业应用全生命周期。主要功能包括应用开发环境、应用市场、微服务架构、应用交付、应用运维、应用级多云管理等。

## PoC

```yaml
id: rainbond-detect

info:
  name: Rainbond 云原生管理平台
  author: zan8in
  severity: info
  verified: true
  description: |-
    Rainbond 是一个云原生应用管理平台，使用简单，不需要懂容器、Kubernetes和底层复杂技术，支持管理多个Kubernetes集群，和管理企业应用全生命周期。主要功能包括应用开发环境、应用市场、微服务架构、应用交付、应用运维、应用级多云管理等。
  reference:
    - https://www.rainbond.com/
  tags: rainbond,finerprint
  created: 2023/08/19

rules:
  r0:
    request:
      method: GET
      path: /console/users/details
    expression: response.status == 403 && response.body.bcontains(b'"code":10405') && response.body.bcontains(b'"msg":"Signature has expired."')
expression: r0()
```

独立文件：[`pocs/2025/2025_rainbond-detect-rainbond-云原生管理平台.yaml`](../../pocs/2025/2025_rainbond-detect-rainbond-云原生管理平台.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/rainbond-detect.yaml
- https://www.rainbond.com/
- https://github.com/goodrain/rainbond
- https://v5.6-docs.rainbond.com/
- https://www.rainbond.io/
- https://v5.7-docs.rainbond.com/en/
- https://gitee.com/rainbond/Rainbond
- https://www.goodrain.com/rainbond/
- https://zhuanlan.zhihu.com/p/547243812
- https://blog.csdn.net/zfw_666666/article/details/126136178
- https://hub.rainbond.com
