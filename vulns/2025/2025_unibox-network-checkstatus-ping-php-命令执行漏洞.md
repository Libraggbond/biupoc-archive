---
title: unibox /network/checkstatus_ping.php 命令执行漏洞
cve: ''
severity: 严重
type: 命令执行
vendor: ''
product: unibox
published: '2025-01-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/1cQSRmaH4YP-JCP2ityrY7-TEDUrULO4V8xq97kh6nXvH4vHpLJ6quanA7_yGd0pfAhEGoT7ak3FZ_6RD1AhvV177_U9gRwF6teiwf7qya-qCA
references:
- https://mrxn.net/jswz/unibox-network-checkstatus_ping-rce.html
- https://ddpoc.com/DVB-2025-9133.html
- https://blog.csdn.net/2303_77176437/article/details/144926789
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://bdziyi.com/55014/
- https://mrxn.net/tag/rce/page/5
---

# unibox /network/checkstatus_ping.php 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1cQSRmaH4YP-JCP2ityrY7-TEDUrULO4V8xq97kh6nXvH4vHpLJ6quanA7_yGd0pfAhEGoT7ak3FZ_6RD1AhvV177_U9gRwF6teiwf7qya-qCA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：命令执行
- **影响产品**：unibox
- **收录日期**：2025-01-17
- **PoC 状态**：Not yet public

## 描述

unibox是一款网络管理设备，提供多种网络管理功能和服务。unibox的 /network/checkstatus_ping.php 接口存在命令执行漏洞，攻击者可以通过该漏洞在目标服务器上执行任意系统命令，可能导致服务器被完全控制，敏感数据泄露或服务中断。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/unibox-network-checkstatus_ping-rce.html
- https://ddpoc.com/DVB-2025-9133.html
- https://blog.csdn.net/2303_77176437/article/details/144926789
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://bdziyi.com/55014/
- https://mrxn.net/tag/rce/page/5
