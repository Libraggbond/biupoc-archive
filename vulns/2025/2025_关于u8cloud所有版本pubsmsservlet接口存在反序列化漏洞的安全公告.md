---
title: 关于U8cloud所有版本pubsmsservlet接口存在反序列化漏洞的安全公告
cve: ''
severity: 高危
type: ''
vendor: 用友
product: U8cloud
published: '2025-11-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/LVkICQ-6VfRnEcs2UbV5zDjmx_1sWqgIcm9ORjr2c3Zyv_J9fzuH6wil-QODr1sudxOBNP8rElhu8Jp6PgMxNzUdcrKEtPio9Zjie5mfgOHLnxOYsLztKXyJ7MgmbLq1L7HoXhKumsHuLTOvyBI
references:
- https://security.yonyou.com/
- https://seclens.info/bulletins/236553
- https://cn-sec.com/archives/4620377.html
- https://mrxn.net/jswz/yonyou-pubsmsservlet-xstream-rce.html
- https://zhuanlan.zhihu.com/p/1962126420613529714
- https://it.shanghaitech.edu.cn/xxaq/list.htm
- https://www.ddpoc.com/DVB-2024-6057.html
- https://comate.baidu.com/zh/page/s0y5eivjdua
---

# 关于U8cloud所有版本pubsmsservlet接口存在反序列化漏洞的安全公告

> 数据来源：[BiuPoC](https://poc.biu.life/ti/LVkICQ-6VfRnEcs2UbV5zDjmx_1sWqgIcm9ORjr2c3Zyv_J9fzuH6wil-QODr1sudxOBNP8rElhu8Jp6PgMxNzUdcrKEtPio9Zjie5mfgOHLnxOYsLztKXyJ7MgmbLq1L7HoXhKumsHuLTOvyBI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：U8cloud
- **收录日期**：2025-11-26
- **PoC 状态**：Not yet public

## 描述

攻击者通过发送恶意数据包，利用反序列化数据包，达到命令执行的效果，导致系统被攻击与控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://security.yonyou.com/
- https://seclens.info/bulletins/236553
- https://cn-sec.com/archives/4620377.html
- https://mrxn.net/jswz/yonyou-pubsmsservlet-xstream-rce.html
- https://zhuanlan.zhihu.com/p/1962126420613529714
- https://it.shanghaitech.edu.cn/xxaq/list.htm
- https://www.ddpoc.com/DVB-2024-6057.html
- https://comate.baidu.com/zh/page/s0y5eivjdua
