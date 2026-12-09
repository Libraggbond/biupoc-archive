---
title: WeiPHP 微信开发平台 _send_by_group 文件 group_id 参数 SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: ''
product: WeiPHP微信开发平台
published: '2023-09-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/AFkE5hAYWK4-I_2FUJ7C3k-TYyLS9YbIAaWCNO8q3J-jhK7kJx58MAyVNHr6PGQE1usZPgiO7SHHxM_hoIOkToUKAtZQCT-LYXO0xqVnFEILVe5dp5ggPf1X9QZCkxU6le5OENCiQGoV
references:
- https://gobysec.net/updates#WeiPHP
---

# WeiPHP 微信开发平台 _send_by_group 文件 group_id 参数 SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/AFkE5hAYWK4-I_2FUJ7C3k-TYyLS9YbIAaWCNO8q3J-jhK7kJx58MAyVNHr6PGQE1usZPgiO7SHHxM_hoIOkToUKAtZQCT-LYXO0xqVnFEILVe5dp5ggPf1X9QZCkxU6le5OENCiQGoV) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：WeiPHP微信开发平台
- **收录日期**：2023-09-28
- **PoC 状态**：Not yet public

## 描述

weiphp 是一个开源，高效，简洁的微信开发平台，基于 oneThink 内容管理框架实现。 weiphp 5.0 版本 _send_by_group 存在 SQL 注入漏洞，攻击者可获取数据库用户名密码等敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#WeiPHP
