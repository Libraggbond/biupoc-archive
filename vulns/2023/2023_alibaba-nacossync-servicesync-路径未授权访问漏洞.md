---
title: Alibaba NacosSync /serviceSync 路径未授权访问漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: alibaba
product: Alibaba Nacos
published: '2023-08-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/IzbrZLSyzujX1mM9RUWEUOiwsXuCjd0A0ixhRgUJqWGwKO5f3YfmvPbYm6TPwVkpMwTf9WwAJfcrffhf4qlOLhbl8jycmg9hdbiJ0DhVHaeE
references: []
---

# Alibaba NacosSync /serviceSync 路径未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/IzbrZLSyzujX1mM9RUWEUOiwsXuCjd0A0ixhRgUJqWGwKO5f3YfmvPbYm6TPwVkpMwTf9WwAJfcrffhf4qlOLhbl8jycmg9hdbiJ0DhVHaeE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：Alibaba Nacos
- **收录日期**：2023-08-13
- **PoC 状态**：Not yet public

## 描述

Nacos 是阿里巴巴推出来的一个新开源项目，是一个更易于构建云原生应用的动态服务发现、配置管理和服务管理平台。致力于帮助发现、配置和管理微服务。Nacos 提供了一组简单易用的特性集，可以快速实现动态服务发现、服务配置、服务元数据及流量管理。NacosSync 是 Nacos 的一个特殊版本，是一个支持多种注册中心的同步组件。使用 /#/serviceSync 路径可以未授权访问到 NacosSync。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
