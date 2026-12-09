---
title: Kubernetes 日志信息泄露漏洞
cve: ''
severity: 中危
type: 敏感信息泄露
vendor: ''
product: Kubernetes
published: '2023-06-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/bKeef1TGvDV_pmsJrbfWLg_irVw4F5TJMlZCJYdLup4dXENUEXvyL8UETwTJweRQ0XN3Oxr2mDFUi3cKbe8
references:
- https://stack.chaitin.com/vuldb/detail/d19e840d-cbad-4fe6-9f63-5f113b25901c
---

# Kubernetes 日志信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/bKeef1TGvDV_pmsJrbfWLg_irVw4F5TJMlZCJYdLup4dXENUEXvyL8UETwTJweRQ0XN3Oxr2mDFUi3cKbe8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：敏感信息泄露
- **影响产品**：Kubernetes
- **收录日期**：2023-06-07
- **PoC 状态**：Not yet public

## 描述

Kubernetes（K8s）是云原生计算基金会（Cloud Native Computing Foundation）的一个开源系统，用于自动部署、扩展和管理容器化应用程序。 Kubernetes secrets-store-csi-driver 1.3.3之前版本存在安全漏洞，该漏洞源于会在日志中公开服务帐户令牌。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/d19e840d-cbad-4fe6-9f63-5f113b25901c
