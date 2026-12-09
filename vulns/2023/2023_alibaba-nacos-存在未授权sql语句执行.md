---
title: Alibaba Nacos 存在未授权SQL语句执行
cve: ''
severity: 高危
type: 未授权访问
vendor: alibaba
product: Alibaba Nacos
published: '2023-09-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/wDBaY-hYMG-w49Y3o1h3PviTItXq-Q1_yqn-JQctqfa4_rd3AdShf-mHBOQJoc9RK4AfmNj5Gi9VQN1MMfNFCBoTeSJ5vo8
references: []
---

# Alibaba Nacos 存在未授权SQL语句执行

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wDBaY-hYMG-w49Y3o1h3PviTItXq-Q1_yqn-JQctqfa4_rd3AdShf-mHBOQJoc9RK4AfmNj5Gi9VQN1MMfNFCBoTeSJ5vo8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：Alibaba Nacos
- **收录日期**：2023-09-06
- **PoC 状态**：Not yet public

## 描述

Nacos 是阿里巴巴推出来的一个新开源项目，是一个更易于构建云原生应用的动态服务发现、配置管理和服务管理平台。致力于帮助发现、配置和管理微服务。Nacos 提供了一组简单易用的特性集，可以快速实现动态服务发现、服务配置、服务元数据及流量管理。该接口在开启Nacos 提供的鉴权的情况下，仍然可以访问到。攻击者可以通过该接口执行SQL语句。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
