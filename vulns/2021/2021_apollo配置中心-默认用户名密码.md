---
title: Apollo配置中心-默认用户名密码
cve: ''
severity: 高危
type: 弱口令
vendor: ''
product: Apollo配置中心
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/63RAkGeopmSRMYpLh6tkk-G7Jyli0ESIexsTk9aIF_EK7m5zVsyjV0ER-m3vnlRnBSzwwvP_wxvhNAxwMP46e4velA
references:
- https://www.ddpoc.com/DVB-2021-71.html
---

# Apollo配置中心-默认用户名密码

> 数据来源：[BiuPoC](https://poc.biu.life/ti/63RAkGeopmSRMYpLh6tkk-G7Jyli0ESIexsTk9aIF_EK7m5zVsyjV0ER-m3vnlRnBSzwwvP_wxvhNAxwMP46e4velA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：弱口令
- **影响产品**：Apollo配置中心
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】Apollo 【漏洞描述】Apollo（阿波罗）是携程框架部门研发的分布式配置中心，能够集中化管理应用不同环境、不同集群的配置，配置修改后能够实时推送到应用端，并且具备规范的权限、流程治理等特性，适用于微服务配置管理场景。默认用户名密码，黑客可直接控制整个配置中心平台，修改所有项目配置影响相关配置所有的所有项目。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-71.html
