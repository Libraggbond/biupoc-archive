---
title: 誉龙视音频综合管理平台 /index.php SQL 注入漏洞
cve: ''
severity: 中危
type: SQL注入
vendor: ''
product: 誉龙视音频综合管理平台
published: '2024-10-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/35HypOjSJC6mCsWqH7VqluguUKFCndlPenqPjywzkRPCHV0NdSYnKlDcQbH_piYEcpnZi8Y9D0PCX5FLV5cYsZZY3oLG_peQrLv8xQ4aK6ZM7M3VdkjNhQ
references: []
---

# 誉龙视音频综合管理平台 /index.php SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/35HypOjSJC6mCsWqH7VqluguUKFCndlPenqPjywzkRPCHV0NdSYnKlDcQbH_piYEcpnZi8Y9D0PCX5FLV5cYsZZY3oLG_peQrLv8xQ4aK6ZM7M3VdkjNhQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SQL注入
- **影响产品**：誉龙视音频综合管理平台
- **收录日期**：2024-10-18
- **PoC 状态**：Not yet public

## 描述

誉龙视音频综合管理平台是深圳誉龙数字技术有限公司基于多年的技术沉淀和项目经验，自主研发的集视音频记录、传输、管理于一体的综合解决方案。该平台支持国产化操作系统和Windows操作系统，能够接入多种类型的记录仪，实现高清实时图传、双向语音对讲、AI应用等功能，为执法工作提供全方位的技术支持。&nbsp;誉龙视音频综合管理平台 RelMedia/FindById 存在SQL注入漏洞，未经身份验证的远程攻击者除了可以利用 SQL 注入漏洞获取数据库中的信息（例如，管理员后台密码、站点的用户个人信息）之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
