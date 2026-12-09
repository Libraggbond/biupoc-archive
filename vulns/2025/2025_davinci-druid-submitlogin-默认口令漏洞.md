---
title: Davinci /druid/submitLogin 默认口令漏洞
cve: ''
severity: 中危
type: 默认口令,AI
vendor: apache
product: Davinci
published: '2025-03-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/yACw3fTY_jOxdgSIzd3-rfYeJVzpzCaYNXkVGB-a2KtUzkaYfDZ6eMY4qQ8CVzvbzwADxFbCP7dqi4DIxnBVh4fjBye45m6h
references:
- https://www.gm7.org/archives/45861
- https://cn-sec.com/archives/3708200.html
- https://blog.csdn.net/qq_40550150/article/details/137080258
- https://github.com/fliggyaa/fscanpoc
- https://git.masonliu.com/MasonLiu/Poc_Scanner/src/commit/7f475bb6d5aed5f9e63014ff57b3e8440a8fec8c/poc/SE-Poc/Esafennet-druid-WeakPass.yaml
- https://github.com/yangzongzhuan/RuoYi/issues/297
- https://github.com/elunez/eladmin/issues/883
---

# Davinci /druid/submitLogin 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/yACw3fTY_jOxdgSIzd3-rfYeJVzpzCaYNXkVGB-a2KtUzkaYfDZ6eMY4qQ8CVzvbzwADxFbCP7dqi4DIxnBVh4fjBye45m6h) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：默认口令,AI
- **影响产品**：Davinci
- **收录日期**：2025-03-21
- **PoC 状态**：Not yet public

## 描述

Davinci 是一个由&nbsp;中国团队（edp963 等贡献者）&nbsp;主导的开源项目。专注于数据可视化与 BI（商业智能）的开源平台，支持拖拽式操作、多数据源对接，适用于企业级数据分析和仪表盘构建。Davinci 系统平台存在弱口令漏洞。攻击者可以通过使用默认的弱口令登录管理平台，进而获取系统的管理权限，可能导致敏感信息泄露、设备配置被篡改等安全问题。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.gm7.org/archives/45861
- https://cn-sec.com/archives/3708200.html
- https://blog.csdn.net/qq_40550150/article/details/137080258
- https://github.com/fliggyaa/fscanpoc
- https://git.masonliu.com/MasonLiu/Poc_Scanner/src/commit/7f475bb6d5aed5f9e63014ff57b3e8440a8fec8c/poc/SE-Poc/Esafennet-druid-WeakPass.yaml
- https://github.com/yangzongzhuan/RuoYi/issues/297
- https://github.com/elunez/eladmin/issues/883
