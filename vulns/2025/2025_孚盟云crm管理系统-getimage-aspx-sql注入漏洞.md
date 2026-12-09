---
title: 孚盟云CRM管理系统 GetImage.aspx SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 孚盟云
product: 孚盟云
published: '2025-07-14 11:29:56'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/jUBVPC62CmGgNhvy1F1Cqp9q2XVsg09TaML3A39NORec166KheyMWG-8Wmz3LjWmWSx57vPiTARQ3aK5vDsmGoEc7cCtwiTPkVOYeeGPuCEg
references:
- https://mrxn.net/jswz/fumacrm-GetImage-MouldID-sqli.html
- https://mrxn.net/tag/sql%E6%B3%A8%E5%85%A5
- https://blog.csdn.net/qq_41904294/article/details/135708887
- https://stack.chaitin.com/vuldb/detail/5d597ea5-4955-4559-ad7d-6849aac9d112
- https://github.com/x-xx-xxx-xxxx/wy876-POC/blob/main/%E5%AD%9A%E7%9B%9F%E4%BA%91/%E5%AD%9A%E7%9B%9F%E4%BA%91%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3ajaxsenddingdingmessage%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.secevery.com/toBugInfo?id=1876575729678598146
- https://mrxn.net/
- https://www.wlaqsys.com/page/4
- https://mrxn.net/jswz/fumacrm-GetPic-FUID-sqli.html
- https://cn-sec.com/archives/tag/%E5%AD%9A%E7%9B%9F%E4%BA%91
---

# 孚盟云CRM管理系统 GetImage.aspx SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/jUBVPC62CmGgNhvy1F1Cqp9q2XVsg09TaML3A39NORec166KheyMWG-8Wmz3LjWmWSx57vPiTARQ3aK5vDsmGoEc7cCtwiTPkVOYeeGPuCEg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：孚盟云
- **收录日期**：2025-07-14 11:29:56
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/fumacrm-GetImage-MouldID-sqli.html
- https://mrxn.net/tag/sql%E6%B3%A8%E5%85%A5
- https://blog.csdn.net/qq_41904294/article/details/135708887
- https://stack.chaitin.com/vuldb/detail/5d597ea5-4955-4559-ad7d-6849aac9d112
- https://github.com/x-xx-xxx-xxxx/wy876-POC/blob/main/%E5%AD%9A%E7%9B%9F%E4%BA%91/%E5%AD%9A%E7%9B%9F%E4%BA%91%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3ajaxsenddingdingmessage%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.secevery.com/toBugInfo?id=1876575729678598146
- https://mrxn.net/
- https://www.wlaqsys.com/page/4
- https://mrxn.net/jswz/fumacrm-GetPic-FUID-sqli.html
- https://cn-sec.com/archives/tag/%E5%AD%9A%E7%9B%9F%E4%BA%91
