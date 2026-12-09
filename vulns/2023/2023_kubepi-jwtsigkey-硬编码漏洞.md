---
title: KubePi jwtsigkey 硬编码漏洞
cve: ''
severity: 严重
type: 不安全的配置
vendor: fit2cloud
product: KubePi
published: '2023-02-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/63NWAPWAGtWWn1Ym1pToXXU662qfZwNxYp3GyxkyuWu4Nppcr4rK3yKwA_UxV4KPJ8aL70lLpqSO
references:
- https://stack.chaitin.com/vuldb/detail/932dc84c-fc68-4c21-8627-eca55cd817a8
---

# KubePi jwtsigkey 硬编码漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/63NWAPWAGtWWn1Ym1pToXXU662qfZwNxYp3GyxkyuWu4Nppcr4rK3yKwA_UxV4KPJ8aL70lLpqSO) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：不安全的配置
- **影响产品**：KubePi
- **收录日期**：2023-02-12
- **PoC 状态**：Not yet public

## 描述

KubePi是一个K8s面板。它允许管理员导入多个Kubernetes集群，并且通过权限控制，将不同cluster、namespace的权限分配给指定用户。 KubePi 1.6.2及以前版本存在信任管理问题漏洞，该漏洞源于其jwt认证功能使用硬编码的jwtsigkey导致所有在线项目的jwtsigkey相同。攻击者可以伪造任何jwt令牌来接管任何在线项目的管理员帐户。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/932dc84c-fc68-4c21-8627-eca55cd817a8
