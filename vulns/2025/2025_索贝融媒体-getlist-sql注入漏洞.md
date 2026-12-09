---
title: 索贝融媒体 getList SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 索贝
product: 索贝融媒体
published: '2025-07-31 15:59:22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/pGpYfJCQdbEHhKuFbl8VUoSGzL84peCxKm7e7WP_m1NzH_0PscALUNTl4mDU0W_y3kLSAEqp26fqZVAIZZpxp7pY
references:
- https://mrxn.net/jswz/sobey-Articlelist-getList-sqli.html
- https://cn-sec.com/archives/4360621.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%88%90%E9%83%BD%E7%B4%A2%E8%B4%9D%E6%95%B0%E7%A0%81%E7%A7%91%E6%8A%80/%E7%B4%A2%E8%B4%9D%E8%9E%8D%E5%AA%92%E4%BD%93search%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-8478.html
- https://cn-sec.com/archives/3425082.html
- https://github.com/Nriver/wy876-POC
---

# 索贝融媒体 getList SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/pGpYfJCQdbEHhKuFbl8VUoSGzL84peCxKm7e7WP_m1NzH_0PscALUNTl4mDU0W_y3kLSAEqp26fqZVAIZZpxp7pY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：索贝融媒体
- **收录日期**：2025-07-31 15:59:22
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/sobey-Articlelist-getList-sqli.html
- https://cn-sec.com/archives/4360621.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%88%90%E9%83%BD%E7%B4%A2%E8%B4%9D%E6%95%B0%E7%A0%81%E7%A7%91%E6%8A%80/%E7%B4%A2%E8%B4%9D%E8%9E%8D%E5%AA%92%E4%BD%93search%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-8478.html
- https://cn-sec.com/archives/3425082.html
- https://github.com/Nriver/wy876-POC
