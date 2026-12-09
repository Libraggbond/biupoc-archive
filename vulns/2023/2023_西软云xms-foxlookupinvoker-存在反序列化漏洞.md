---
title: 西软云XMS FoxLookupInvoker 存在反序列化漏洞
cve: ''
severity: 严重
type: 反序列化漏洞
vendor: ''
product: 西软云XMS
published: '2023-12-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/vFr0ey8YplmSytGaLa5tXai34xJglrsjz0QAx5HvWqDlRUEhErYqnJ4cYWVVzvz3vgc0Ls56FRriOjegEcpCv-oueg7X11UeP8ySXYxG93VN
references:
- https://www.ddpoc.com/DVB-2023-5848.html
---

# 西软云XMS FoxLookupInvoker 存在反序列化漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/vFr0ey8YplmSytGaLa5tXai34xJglrsjz0QAx5HvWqDlRUEhErYqnJ4cYWVVzvz3vgc0Ls56FRriOjegEcpCv-oueg7X11UeP8ySXYxG93VN) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：反序列化漏洞
- **影响产品**：西软云XMS
- **收录日期**：2023-12-29
- **PoC 状态**：Not yet public

## 描述

西软云XMS是基于云平台只数据中心开发的支持多店、多语言、多平台的酒店管理系统。致力于以新一代云架构为国内四，五星级中高端酒店提供灵活、高度整合酒店业务，助力酒店智能转型升级。西软云XMS/fox-invoker/FoxLookuplnvoker接口处存在反序列化漏洞，未经身份认证的攻击者可利用此漏执行任意代码，获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2023-5848.html
