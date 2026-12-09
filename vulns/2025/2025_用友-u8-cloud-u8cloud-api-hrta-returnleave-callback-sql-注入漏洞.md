---
title: 用友 U8 Cloud /u8cloud/api/hrta/returnleave/callback SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: 用友
product: 用友U8 Cloud
published: '2025-08-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ewDzcw7Cm5kXz7ZdFpdJ8kros9xRmmuL3geB3YmJSPd9YzRHOs-8GGdEu_6GyEF5H-YLuPwvkSLFGf_68OcmgjYxiVfM8iW8nmIAEq660jcj5Tcq1MUhSaetRrrrEg
references:
- https://blog.csdn.net/wan___she__pi/article/details/138067455
- https://blog.csdn.net/qq_36618918/article/details/137913919
- https://www.ihonker.com/thread-32826-1-1.html
- https://zhi.oscs1024.com/5403.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3MultiRepChooseAction%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/yonyou-u8cloud-QuerySoapServlet-sqli.html
- https://cn-sec.com/archives/3371215.html
- https://blog.csdn.net/weixin_45790890/article/details/141966895
---

# 用友 U8 Cloud /u8cloud/api/hrta/returnleave/callback SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ewDzcw7Cm5kXz7ZdFpdJ8kros9xRmmuL3geB3YmJSPd9YzRHOs-8GGdEu_6GyEF5H-YLuPwvkSLFGf_68OcmgjYxiVfM8iW8nmIAEq660jcj5Tcq1MUhSaetRrrrEg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：用友U8 Cloud
- **收录日期**：2025-08-21
- **PoC 状态**：Not yet public

## 描述

用友 U8 Cloud 是一款企业管理软件，广泛应用于企业的财务、人力资源等管理领域。该漏洞存在于 /u8cloud/api/hrta/returnleave/callback 接口中，攻击者可以通过构造恶意的 SQL 语句注入到数据库中，进而获取敏感信息或对数据库进行恶意操作。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://blog.csdn.net/wan___she__pi/article/details/138067455
- https://blog.csdn.net/qq_36618918/article/details/137913919
- https://www.ihonker.com/thread-32826-1-1.html
- https://zhi.oscs1024.com/5403.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3MultiRepChooseAction%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/yonyou-u8cloud-QuerySoapServlet-sqli.html
- https://cn-sec.com/archives/3371215.html
- https://blog.csdn.net/weixin_45790890/article/details/141966895
