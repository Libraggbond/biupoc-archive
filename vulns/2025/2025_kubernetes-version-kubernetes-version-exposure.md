---
title: 'kubernetes-version: Kubernetes Version Exposure'
cve: ''
severity: 低危
type: ''
vendor: ''
product: kubernetes-version
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/kubernetes-version.yaml
biupoc_url: https://poc.biu.life/ti/chv-ecP4Bgo9PvYUgGBOWp7XbN1NMPO_4V1G6JS-9zhy6ncR2tpIDCwgHyR_5QzzKUEtLXxfqnQ1uow
references:
- https://s4e.io/tools/kubernetes-version-disclosure-vulnerability-scanner
- https://www.scribd.com/document/750003702/nykaa
- https://raesene.github.io/blog/2022/07/03/lets-talk-about-kubernetes-on-the-internet/
- https://kubernetes.io/releases/
- https://security.snyk.io/package/linux/debian%3A11/kubernetes
- https://www.aikido.dev/blog/kubernetes-security-vulnerabilities
- https://endoflife.date/kubernetes
---

# kubernetes-version: Kubernetes Version Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/chv-ecP4Bgo9PvYUgGBOWp7XbN1NMPO_4V1G6JS-9zhy6ncR2tpIDCwgHyR_5QzzKUEtLXxfqnQ1uow) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：kubernetes-version
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Searches for exposed Kubernetes API servers which return version information unauthenticated

## PoC

```yaml
id: kubernetes-version

info:
  name: Kubernetes Version Exposure
  author: raesene
  severity: info
  verified: true
  description: |-
    Searches for exposed Kubernetes API servers which return version information unauthenticated
  tags: kubernetes,version,detect
  created: 2024/01/05

rules:
  r0:
    request:
      method: GET
      path: /version
    expression: response.status == 200 && response.body.bcontains(b"gitVersion") && response.body.bcontains(b"goVersion") && response.body.bcontains(b"platform")
expression: r0()
```

独立文件：[`pocs/2025/2025_kubernetes-version-kubernetes-version-exposure.yaml`](../../pocs/2025/2025_kubernetes-version-kubernetes-version-exposure.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/kubernetes-version.yaml
- https://s4e.io/tools/kubernetes-version-disclosure-vulnerability-scanner
- https://www.scribd.com/document/750003702/nykaa
- https://raesene.github.io/blog/2022/07/03/lets-talk-about-kubernetes-on-the-internet/
- https://kubernetes.io/releases/
- https://security.snyk.io/package/linux/debian%3A11/kubernetes
- https://www.aikido.dev/blog/kubernetes-security-vulnerabilities
- https://endoflife.date/kubernetes
