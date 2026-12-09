---
title: Nacos Jraft 服务文件读取漏洞
cve: ''
severity: 中危
type: 文件读取
vendor: nacos
product: Nacos Jraft
published: '2024-08-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/M57WCD6mqL__xxe_IkdbxExJBHfZ-5Ep4phUg-n3t_8Pv9c2_XSyl0UFL_r2lWOOOCjTzWChx608WagPHKKs
references: []
---

# Nacos Jraft 服务文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/M57WCD6mqL__xxe_IkdbxExJBHfZ-5Ep4phUg-n3t_8Pv9c2_XSyl0UFL_r2lWOOOCjTzWChx608WagPHKKs) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：文件读取
- **影响产品**：Nacos Jraft
- **收录日期**：2024-08-30
- **PoC 状态**：Not yet public

## 描述

NACOS 是阿里巴巴推出来的一个新开源项目，是一个更易于构建云原生应用的动态服务发现、配置管理和服务管理平台。致力于帮助发现、配置和管理微服务。Nacos 提供了一组简单易用的特性集，可以快速实现动态服务发现、服务配置、服务元数据及流量管理。&nbsp;在Nacos&lt;=2.4.0.1版本中集群模式启动下的NACOS Jraft端口（默认值7848）存在任意文件读取的漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
