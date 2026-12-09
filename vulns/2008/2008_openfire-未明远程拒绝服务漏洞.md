---
title: Openfire 未明远程拒绝服务漏洞
cve: ''
severity: 中危
type: 拒绝服务
vendor: igniterealtime
product: Openfire
published: '2008-04-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/bzwoxJC9GhcuglhX-8MT0YNoyDRyIC2LEIgZcbG-5U_EljDhGjnwlyczBXGNczi3LOP1ZJE5W3ZIFc3vULmqI27d
references: []
---

# Openfire 未明远程拒绝服务漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/bzwoxJC9GhcuglhX-8MT0YNoyDRyIC2LEIgZcbG-5U_EljDhGjnwlyczBXGNczi3LOP1ZJE5W3ZIFc3vULmqI27d) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：拒绝服务
- **影响产品**：Openfire
- **收录日期**：2008-04-12
- **PoC 状态**：Not yet public

## 描述

Ignite Realtime Openfire 3.4.5中的ConnectionManagerImpl.java，远程认证用户通过在未读取这些信息的情况下触发大量溢出的队列，引起拒绝服务攻击(后台程序存储损耗)。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
