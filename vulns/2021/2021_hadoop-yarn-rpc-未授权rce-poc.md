---
title: Hadoop Yarn RPC 未授权RCE PoC
cve: ''
severity: 低危
type: 远程命令执行
vendor: ''
product: Hadoop Yarn
published: '2021-11-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/VSFXdy1ctTLJYbS9u2vtIWbFJQNTdljCepKpNZUuzkHjP856XBMOHwRw6UsHSmQvL23fa90VmcY
references:
- https://www.ddpoc.com/DVB-2021-3064.html
---

# Hadoop Yarn RPC 未授权RCE PoC

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VSFXdy1ctTLJYbS9u2vtIWbFJQNTdljCepKpNZUuzkHjP856XBMOHwRw6UsHSmQvL23fa90VmcY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：远程命令执行
- **影响产品**：Hadoop Yarn
- **收录日期**：2021-11-29
- **PoC 状态**：Not yet public

## 描述

Hadoop Yarn RPC存在未授权访问漏洞，此漏洞存在于Hadoop的核心组件Hadoop Yarn中，因HadoopYarn默认对外开放RPC服务，导致远程攻击者可利用此未授权漏洞并通过RPC服务执行任意命令，从而达到控制目标服务器的目的，鉴于此漏洞为高危状态，危害较大，且细节已公开、被在野利用，建议所有使用ApacheHadoop的用户及时进行自查并采取安全措施。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-3064.html
