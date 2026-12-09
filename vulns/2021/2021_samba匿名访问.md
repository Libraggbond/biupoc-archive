---
title: Samba匿名访问
cve: ''
severity: 中危
type: 信息泄漏
vendor: ''
product: Samba
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/EJ_3Gw3bUj-S9H-iop195JVzkC8hkTUFZLKG_4nvG23GOlmjks27NH9y
references:
- https://www.ddpoc.com/DVB-2021-2129.html
---

# Samba匿名访问

> 数据来源：[BiuPoC](https://poc.biu.life/ti/EJ_3Gw3bUj-S9H-iop195JVzkC8hkTUFZLKG_4nvG23GOlmjks27NH9y) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：信息泄漏
- **影响产品**：Samba
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

SMB（服务器消息块）是一种协议，它允许同一网络上的资源共享文件，浏览网络并通过网络进行打印。它最初用于Windows，但是Unix系统可以通过Samba使用SMB。攻击者可以通过匿名用户访问samba共享的文件目录，上传和下载文件，如果共享的目录就是网站目录，就可能直接导致网站被攻击者完全控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2129.html
