---
title: 通达OA /general/bbs/delete.php SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 通达
product: 通达OA
published: '2025-02-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/4x9h0ZREyZgvTmoRuN8PZuZVVQDXKpBUxVNd_n1Qy0zscb9H413ceL6ozf6_VG5Mpwtvqk7NRsJEIS8QWMx5latmkMaeP4OClwTa
references:
- https://github.com/izj007/wechat/blob/main/articles/%5B%E5%B1%B1%E6%B5%B7%E4%B9%8B%E5%85%B3%5D-2023-11-13-%E9%80%9A%E8%BE%BEOA%202017%E5%A4%9A%E4%B8%AAdelete%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9EPOC%E5%90%88%E9%9B%86.md
- https://avd.aliyun.com/detail?id=AVD-2023-5682
- https://www.aqtd.com/nd.jsp?id=4993
- https://vuldb.com/?id.248245
- https://cn-sec.com/archives/2243343.html
- https://avd.aliyun.com/detail?id=AVD-2023-5030
- https://www.ddpoc.com/DVB-2024-7220.html
- https://github.com/izj007/wechat/blob/main/articles/%5B%E4%B8%8D%E5%A4%9F%E5%AE%89%E5%85%A8%5D-2023-8-7-CVE-2023-4165%EF%BC%9A%E9%80%9A%E8%BE%BEOA%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_44877321/article/details/129021869
- https://rivers.chaitin.cn/blog/cq949d10lnechd242ph0
---

# 通达OA /general/bbs/delete.php SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4x9h0ZREyZgvTmoRuN8PZuZVVQDXKpBUxVNd_n1Qy0zscb9H413ceL6ozf6_VG5Mpwtvqk7NRsJEIS8QWMx5latmkMaeP4OClwTa) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：通达OA
- **收录日期**：2025-02-12
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/izj007/wechat/blob/main/articles/%5B%E5%B1%B1%E6%B5%B7%E4%B9%8B%E5%85%B3%5D-2023-11-13-%E9%80%9A%E8%BE%BEOA%202017%E5%A4%9A%E4%B8%AAdelete%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9EPOC%E5%90%88%E9%9B%86.md
- https://avd.aliyun.com/detail?id=AVD-2023-5682
- https://www.aqtd.com/nd.jsp?id=4993
- https://vuldb.com/?id.248245
- https://cn-sec.com/archives/2243343.html
- https://avd.aliyun.com/detail?id=AVD-2023-5030
- https://www.ddpoc.com/DVB-2024-7220.html
- https://github.com/izj007/wechat/blob/main/articles/%5B%E4%B8%8D%E5%A4%9F%E5%AE%89%E5%85%A8%5D-2023-8-7-CVE-2023-4165%EF%BC%9A%E9%80%9A%E8%BE%BEOA%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_44877321/article/details/129021869
- https://rivers.chaitin.cn/blog/cq949d10lnechd242ph0
