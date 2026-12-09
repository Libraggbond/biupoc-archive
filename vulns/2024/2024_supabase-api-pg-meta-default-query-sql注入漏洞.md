---
title: Supabase /api/pg-meta/default/query SQL注入漏洞
cve: ''
severity: 严重
type: SQL注入,AI
vendor: ''
product: Supabase
published: '2024-11-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ydTCs71xcJm7CQJkzxH5bEUNho3-F8f9cg5h-xnuccKzs1tZq04Oowgu8aHZmWU77cHW5ektLXedtPh3h9Gel45Wz1mNQGlxNfkaXg
references:
- https://avd.aliyun.com/detail?id=AVD-2024-24213
- https://www.northit.co.uk/cve/2024/24213
- https://nvd.nist.gov/vuln/detail/CVE-2024-24213
- https://www.sentinelone.com/vulnerability-database/cve-2024-24213/
- https://blog.csdn.net/m0_61368098/article/details/126477320
- https://cn-sec.com/archives/tag/supabase
- https://vulert.com/vuln-db/CVE-2024-24213
- https://github.com/940198871/Vulnerability-details/blob/main/CVE-2024-24213
---

# Supabase /api/pg-meta/default/query SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ydTCs71xcJm7CQJkzxH5bEUNho3-F8f9cg5h-xnuccKzs1tZq04Oowgu8aHZmWU77cHW5ektLXedtPh3h9Gel45Wz1mNQGlxNfkaXg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入,AI
- **影响产品**：Supabase
- **收录日期**：2024-11-21
- **PoC 状态**：Not yet public

## 描述

Supabase 是一个开源的 Firebase 替代品，提供后端服务。该漏洞存在于Supabase的/api/pg-meta/default/query接口，由于未对用户输入进行校验和过滤，攻击者可以通过构造恶意SQL语句，执行任意SQL命令，从而获取数据库中的敏感信息，甚至可能进一步获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2024-24213
- https://www.northit.co.uk/cve/2024/24213
- https://nvd.nist.gov/vuln/detail/CVE-2024-24213
- https://www.sentinelone.com/vulnerability-database/cve-2024-24213/
- https://blog.csdn.net/m0_61368098/article/details/126477320
- https://cn-sec.com/archives/tag/supabase
- https://vulert.com/vuln-db/CVE-2024-24213
- https://github.com/940198871/Vulnerability-details/blob/main/CVE-2024-24213
