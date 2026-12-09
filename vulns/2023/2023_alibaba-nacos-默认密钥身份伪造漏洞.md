---
title: Alibaba Nacos 默认密钥身份伪造漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: alibaba
product: Alibaba Nacos
published: '2023-03-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/O6konYizi5afd53rOlk8QUvIciZ3MJmOZ1KwfUuBU8EyCsaMA_BOuu57Ha5gXjGhXySHmSN5KkQTiaGx3cpOSGJ3B1vba4s
references: []
---

# Alibaba Nacos 默认密钥身份伪造漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/O6konYizi5afd53rOlk8QUvIciZ3MJmOZ1KwfUuBU8EyCsaMA_BOuu57Ha5gXjGhXySHmSN5KkQTiaGx3cpOSGJ3B1vba4s) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：Alibaba Nacos
- **收录日期**：2023-03-14
- **PoC 状态**：Not yet public

## 描述

Nacos 是阿里巴巴推出来的一个新开源项目，是一个更易于构建云原生应用的动态服务发现、配置管理和服务管理平台。致力于帮助发现、配置和管理微服务。Nacos 提供了一组简单易用的特性集，可以快速实现动态服务发现、服务配置、服务元数据及流量管理。Nacos 在默认配置下使用固定的 JWT token 密钥来对用户进行认证鉴权，由于 Nacos 是开源项目，该密钥是公开已知的，因此未授权的攻击者可用此固定密钥伪造任意用户身份登录 Nacos，管理操作后台接口功能。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
