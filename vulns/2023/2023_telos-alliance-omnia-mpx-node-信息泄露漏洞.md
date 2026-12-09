---
title: Telos Alliance Omnia MPX Node 信息泄露漏洞
cve: ''
severity: 中危
type: 信息泄漏
vendor: ''
product: Telos Alliance Omnia MPX Node
published: '2023-04-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/xpYTbxkLPyLsOJ0v95hhqmHKd1Rsk_Fit5u5I_HITeG531c-a3DLRohBh4kgn4K1tYWgjeoie2TV8P46ogRadvHE3S1I9WAhukz4
references:
- https://www.ddpoc.com/DVB-2023-4032.html
---

# Telos Alliance Omnia MPX Node 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xpYTbxkLPyLsOJ0v95hhqmHKd1Rsk_Fit5u5I_HITeG531c-a3DLRohBh4kgn4K1tYWgjeoie2TV8P46ogRadvHE3S1I9WAhukz4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：信息泄漏
- **影响产品**：Telos Alliance Omnia MPX Node
- **收录日期**：2023-04-21
- **PoC 状态**：Not yet public

## 描述

Telos Alliance Omnia MPX Node是美国Telos Alliance公司的一个专用硬件编解码器。能够利用 Omnia μMPXTM算法以低至 320 kbps 的数据速率发送或接收完整的 FM 信号，非常适合容量有限的网络（包括 IP无线电）。该漏洞源于/appConfig/userDB.json 存在本地文件泄露漏洞。攻击者利用该漏洞提升权限到 root 并执行任意命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2023-4032.html
