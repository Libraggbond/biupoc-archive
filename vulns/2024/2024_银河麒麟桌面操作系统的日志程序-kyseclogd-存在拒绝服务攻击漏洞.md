---
title: 银河麒麟桌面操作系统的日志程序(kyseclogd)存在拒绝服务攻击漏洞
cve: ''
severity: 中危
type: 其他
vendor: ''
product: 银河麒麟桌面操作系统
published: '2024-05-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/zF_nxAhU6JKg1Jxc3qwDOwxZYg2jeEWzn7ewecqttgqxEvLxOkTQtHtuNmoqksETRspqLPOr8VX-g0ThwqpTBml1FhNBnmQ8XAIDzH3erkaZk2dfq7zC_IPRBrjt_PEvbY1I9TfdEVytEoNynexXBsw
references:
- https://www.ddpoc.com/DVB-2024-7047.html
---

# 银河麒麟桌面操作系统的日志程序(kyseclogd)存在拒绝服务攻击漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zF_nxAhU6JKg1Jxc3qwDOwxZYg2jeEWzn7ewecqttgqxEvLxOkTQtHtuNmoqksETRspqLPOr8VX-g0ThwqpTBml1FhNBnmQ8XAIDzH3erkaZk2dfq7zC_IPRBrjt_PEvbY1I9TfdEVytEoNynexXBsw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：其他
- **影响产品**：银河麒麟桌面操作系统
- **收录日期**：2024-05-07
- **PoC 状态**：Not yet public

## 描述

银河麒麟桌面操作系统的日志程序(kyseclogd)在解析客户端发送的日志数据时，未对日志类型参数进行安全检查。远程攻击者可以构造恶意的日志类型参数，发送到日志程序进行解析，从而使日志程序读取日志类型字符串数组时越界，导致程序崩溃。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-7047.html
