---
title: Alibaba Nacos Jraft 反序列化漏洞
cve: ''
severity: 严重
type: 反序列化漏洞
vendor: alibaba
product: Alibaba Nacos
published: '2023-06-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Ozo9QfkaYi8AMnQAIZtdKw12yjj8cBOxTLp1E05kX5lq03MSgqQMLWMFdUBtC4P6cxw6KVTCywqlyleuHVHG
references: []
---

# Alibaba Nacos Jraft 反序列化漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Ozo9QfkaYi8AMnQAIZtdKw12yjj8cBOxTLp1E05kX5lq03MSgqQMLWMFdUBtC4P6cxw6KVTCywqlyleuHVHG) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：反序列化漏洞
- **影响产品**：Alibaba Nacos
- **收录日期**：2023-06-05
- **PoC 状态**：Not yet public

## 描述

Nacos 是阿里巴巴推出来的一个新开源项目，是一个更易于构建云原生应用的动态服务发现、配置管理和服务管理平台。致力于帮助发现、配置和管理微服务。Nacos 提供了一组简单易用的特性集，可以快速实现动态服务发现、服务配置、服务元数据及流量管理。Nacos在对部分Jraft请求处理时，使用Hessian 进行反序列化未限制而造成的RCE漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
