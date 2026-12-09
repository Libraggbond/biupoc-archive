---
title: Kubernetes 路径遍历漏洞
cve: ''
severity: 中危
type: 路径遍历
vendor: ''
product: Kubernetes
published: '2023-03-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/q4EfNja2tirqZsqiNv2VbEtuSniTT9gericIOVtp74JvJUbul0sDQW13gFLalo9kH3zoxJ0q
references:
- https://stack.chaitin.com/vuldb/detail/61fc0f5d-a2a7-4685-9a7e-095f54cad018
---

# Kubernetes 路径遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/q4EfNja2tirqZsqiNv2VbEtuSniTT9gericIOVtp74JvJUbul0sDQW13gFLalo9kH3zoxJ0q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：路径遍历
- **影响产品**：Kubernetes
- **收录日期**：2023-03-02
- **PoC 状态**：Not yet public

## 描述

Kubernetes（K8s）是云原生计算基金会（Cloud Native Computing Foundation）的一个开源系统，用于自动部署、扩展和管理容器化应用程序。 Kubernetes kube-apiserver存在安全漏洞，该漏洞源于攻击者可以通过自定义资源绕过对数据的访问限制，从而读取敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/61fc0f5d-a2a7-4685-9a7e-095f54cad018
