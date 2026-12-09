---
title: REBUILD /files/list-file SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ruifang-tech
product: Rebuild
published: '2024-11-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/aX5gx03oJqC54rRZTvsH3bOEkPibHGnwD99asZuqZ8rNz90pQaf0B_sR8eglMlhAAa5UFqvfCIHRnKqcUDUL
references:
- https://github.com/getrebuild/rebuild/issues/598
- https://www.secevery.com/toBugInfo?id=1858773433943113729
- https://vuldb.com/zh/?id.223743
- https://vuldb.com/?id.223743
- https://cve.imfht.com/detail/CVE-2023-1612
- https://avd.aliyun.com/detail?id=AVD-2023-1610
---

# REBUILD /files/list-file SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/aX5gx03oJqC54rRZTvsH3bOEkPibHGnwD99asZuqZ8rNz90pQaf0B_sR8eglMlhAAa5UFqvfCIHRnKqcUDUL) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：Rebuild
- **收录日期**：2024-11-19
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/getrebuild/rebuild/issues/598
- https://www.secevery.com/toBugInfo?id=1858773433943113729
- https://vuldb.com/zh/?id.223743
- https://vuldb.com/?id.223743
- https://cve.imfht.com/detail/CVE-2023-1612
- https://avd.aliyun.com/detail?id=AVD-2023-1610
