---
title: 用友 U8 Cloud AppPhoneServletService SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 用友
product: 用友U8 Cloud
published: '2023-12-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/lporRfMpjd8rrMIc9kJUxvYJHIuWGb67vjdbNK0v2NXN-eA4LkOVapQDrwyCRHBxSxgIXQhHj3t0Muh9StExvy-54wBwlVKD6qnMnEY
references:
- https://cn-sec.com/archives/2532465.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3approveservlet%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://starmap.dbappsecurity.com.cn/info/7219
- https://blog.csdn.net/weixin_45790890/article/details/141966895
- https://cn-sec.com/archives/2380528.html
- https://idocdown.com/app/articles/blogs/detail/12240
- https://github.com/luck-ying/Library-POC/blob/master/%E7%94%A8%E5%8F%8B/%E7%94%A8%E5%8F%8BU8C-AppPhoneServletService-SQL%E6%B3%A8%E5%85%A5.py
- https://www.xway.cn/bug/vulnerability.php?id=119&page=7
- https://cn-sec.com/archives/tag/appphoneservletservice
---

# 用友 U8 Cloud AppPhoneServletService SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/lporRfMpjd8rrMIc9kJUxvYJHIuWGb67vjdbNK0v2NXN-eA4LkOVapQDrwyCRHBxSxgIXQhHj3t0Muh9StExvy-54wBwlVKD6qnMnEY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：用友U8 Cloud
- **收录日期**：2023-12-27
- **PoC 状态**：Not yet public

## 描述

U8cloud系统AppPhoneServletService接口存在SQL注入漏洞,攻击者未经授权可以访问数据库中的数据，从而盗取用户数据，造成用户信息泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/2532465.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3approveservlet%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://starmap.dbappsecurity.com.cn/info/7219
- https://blog.csdn.net/weixin_45790890/article/details/141966895
- https://cn-sec.com/archives/2380528.html
- https://idocdown.com/app/articles/blogs/detail/12240
- https://github.com/luck-ying/Library-POC/blob/master/%E7%94%A8%E5%8F%8B/%E7%94%A8%E5%8F%8BU8C-AppPhoneServletService-SQL%E6%B3%A8%E5%85%A5.py
- https://www.xway.cn/bug/vulnerability.php?id=119&page=7
- https://cn-sec.com/archives/tag/appphoneservletservice
