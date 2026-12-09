---
title: 新中新校园管理系统 /GetBindOpenIdDetails SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 新中新校园管理系统
published: '2024-11-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/K-RQJlRIpxXtpKjkFf-BSSp_bHckBeQIDZJEJLgEwCKBB3carIu_b9b5Zu1mafcW76DA5CoL-NzAD-HnatOMWN9u6YeohnY07j4-7QHfz0BMl8bmHt-gFb1y1rU
references:
- https://mrxn.net/jswz/ProductInfoJF-sqli.html
- https://www.secevery.com/toBugInfo?id=1858448795283275778
- https://github.com/Sec-Fork/POC-20241008/blob/main/%E6%96%B0%E4%B8%AD%E6%96%B0%E4%B8%AD%E5%B0%8F%E5%AD%A6%E6%99%BA%E6%85%A7%E6%A0%A1%E5%9B%AD%E4%BF%A1%E6%81%AF%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E6%96%B0%E4%B8%AD%E6%96%B0%E4%B8%AD%E5%B0%8F%E5%AD%A6%E6%99%BA%E6%85%A7%E6%A0%A1%E5%9B%AD%E4%BF%A1%E6%81%AF%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FUpload%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
---

# 新中新校园管理系统 /GetBindOpenIdDetails SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/K-RQJlRIpxXtpKjkFf-BSSp_bHckBeQIDZJEJLgEwCKBB3carIu_b9b5Zu1mafcW76DA5CoL-NzAD-HnatOMWN9u6YeohnY07j4-7QHfz0BMl8bmHt-gFb1y1rU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：新中新校园管理系统
- **收录日期**：2024-11-21
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/ProductInfoJF-sqli.html
- https://www.secevery.com/toBugInfo?id=1858448795283275778
- https://github.com/Sec-Fork/POC-20241008/blob/main/%E6%96%B0%E4%B8%AD%E6%96%B0%E4%B8%AD%E5%B0%8F%E5%AD%A6%E6%99%BA%E6%85%A7%E6%A0%A1%E5%9B%AD%E4%BF%A1%E6%81%AF%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E6%96%B0%E4%B8%AD%E6%96%B0%E4%B8%AD%E5%B0%8F%E5%AD%A6%E6%99%BA%E6%85%A7%E6%A0%A1%E5%9B%AD%E4%BF%A1%E6%81%AF%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FUpload%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
