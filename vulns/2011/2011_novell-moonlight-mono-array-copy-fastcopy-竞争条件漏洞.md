---
title: Novell Moonlight Mono Array.Copy 'FastCopy'竞争条件漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: Moonlight Mono
published: '2011-04-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/1H4U9DqpfR94FuJplVVjhDf8SUx8MRnr-EvYmScARSyb3YkaJu8Tz2jXx7cKzxjn1mhKxKiJAmf6QDWlqW0Y8qdd8tW6HzX9I4btOLWenYmrX84
references:
- https://stack.chaitin.com/vuldb/detail/712968d7-61c7-43ea-9de7-b6865ae9c02d
---

# Novell Moonlight Mono Array.Copy 'FastCopy'竞争条件漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1H4U9DqpfR94FuJplVVjhDf8SUx8MRnr-EvYmScARSyb3YkaJu8Tz2jXx7cKzxjn1mhKxKiJAmf6QDWlqW0Y8qdd8tW6HzX9I4btOLWenYmrX84) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：Moonlight Mono
- **收录日期**：2011-04-14
- **PoC 状态**：Not yet public

## 描述

Mono是一个自由开源的项目。该项目的目标是创建一系列符合ECMA标准（Ecma-334和Ecma-335）的.NET工具，包括C#编译器和通用语言架构。 当使用Moonlight 2.4.1之前的2.x版本或者3.99.3之前的3.x版本时，Mono中的metadata/icall.c的Array.Copy方法中的FastCopy最优化存在竞争条件漏洞。远程攻击者可以借助特制媒体文件（该文件中的线程在类型检查之后而不是在执行复制操作之前做出改变），触发缓冲区溢出和修改内部数据结构，并导致拒绝服务（插件崩溃）或者破坏安全管理器的内部状态。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/712968d7-61c7-43ea-9de7-b6865ae9c02d
