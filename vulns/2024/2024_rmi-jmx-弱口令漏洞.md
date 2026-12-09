---
title: RMI-JMX 弱口令漏洞
cve: ''
severity: 严重
type: 弱口令
vendor: ''
product: RMI-JMX
published: '2024-01-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/X3oBEyBAR5m1Xl6xP55kawM6GXKPF-OA0GsnpbvUZErex9LituXjC-s8AIaUQ8LX
references: []
---

# RMI-JMX 弱口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/X3oBEyBAR5m1Xl6xP55kawM6GXKPF-OA0GsnpbvUZErex9LituXjC-s8AIaUQ8LX) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：弱口令
- **影响产品**：RMI-JMX
- **收录日期**：2024-01-25
- **PoC 状态**：Not yet public

## 描述

JMX 是用于监视和管理正在运行的 Java 虚拟机。这个远程对象是启动 JMX 连接的入口点。客户端调用 newClient 方法通常会传递一个包含连接选项(例如凭据)的 HashMap。如果这个凭据被攻击者猜测成功，则会导致远程代码执行等安全问题

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
