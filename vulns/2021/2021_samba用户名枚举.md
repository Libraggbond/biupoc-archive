---
title: Samba用户名枚举
cve: ''
severity: 中危
type: 信息泄漏
vendor: ''
product: Samba
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/sakDPuWcvLiaEdfS_bhLpbMKaasc7HbPQzCnZHXCi8Ja2s7CXrqYhrMgafMk
references:
- https://www.ddpoc.com/DVB-2021-2128.html
---

# Samba用户名枚举

> 数据来源：[BiuPoC](https://poc.biu.life/ti/sakDPuWcvLiaEdfS_bhLpbMKaasc7HbPQzCnZHXCi8Ja2s7CXrqYhrMgafMk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：信息泄漏
- **影响产品**：Samba
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

SMB（服务器消息块）是一种协议，它允许同一网络上的资源共享文件，浏览网络并通过网络进行打印。它最初用于Windows，但是Unix系统可以通过Samba使用SMB。攻击者可以通过rpc枚举Samba的用户名信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2128.html
