---
title: 方德桌面操作系统openvswitch内核本地提权漏洞
cve: ''
severity: 高危
type: 其他
vendor: ''
product: 方德桌面操作系统
published: '2024-04-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/l-3bb-mdN6VGdKQ9uvCKYL0lKfAHyRg2GYG8BGW9We-7zovwzz_ruMd9XXKTaKx_M8a8DuH33D1wxYhaq_D1IctqHagSY249tu1snJSAeE8YWQb9GhQ
references:
- https://www.ddpoc.com/DVB-2024-6845.html
---

# 方德桌面操作系统openvswitch内核本地提权漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/l-3bb-mdN6VGdKQ9uvCKYL0lKfAHyRg2GYG8BGW9We-7zovwzz_ruMd9XXKTaKx_M8a8DuH33D1wxYhaq_D1IctqHagSY249tu1snJSAeE8YWQb9GhQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：其他
- **影响产品**：方德桌面操作系统
- **收录日期**：2024-04-22
- **PoC 状态**：Not yet public

## 描述

方德桌面版使用了openvswitch内核模块，该内核模块负责系统数据流的交换，会同netlink进行通信，在reserve_sfa_size函数中检查bufsize时检查不当，导致大于0x8000大小的缓冲区可以绕过边界检查，进而在copy_action的memcpy函数产生越界写，之后可以使用msg_msg堆喷占位的方式实现内核提权。导致本地提权漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-6845.html
