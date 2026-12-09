---
title: 联软安全摆渡系统 queryLinkInfo SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 联软安全摆渡系统
published: '2025-07-11 14:05:05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/-EfEY9EMjfr1hE16iLwglVJOJ5S_2EKToXS_TiBsjpVYjSw2HTb1wC9jDDFRVy_90QR7CgpgiBLxTRW3Lkozqp6v1wXsTqAPEDYryaTarvfe
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E8%81%94%E8%BD%AF/%E8%81%94%E8%BD%AF%E5%AE%89%E6%B8%A1%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3queryLinklnfo%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://avd.aliyun.com/detail?id=AVD-2025-1805621
- https://blog.csdn.net/l1593572468/article/details/138914709
---

# 联软安全摆渡系统 queryLinkInfo SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-EfEY9EMjfr1hE16iLwglVJOJ5S_2EKToXS_TiBsjpVYjSw2HTb1wC9jDDFRVy_90QR7CgpgiBLxTRW3Lkozqp6v1wXsTqAPEDYryaTarvfe) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：联软安全摆渡系统
- **收录日期**：2025-07-11 14:05:05
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E8%81%94%E8%BD%AF/%E8%81%94%E8%BD%AF%E5%AE%89%E6%B8%A1%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3queryLinklnfo%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://avd.aliyun.com/detail?id=AVD-2025-1805621
- https://blog.csdn.net/l1593572468/article/details/138914709
