---
title: 用友NC系统pagesServlet接口SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 用友
product: 用友NC系统
published: '2025-08-11 10:46:03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ka6kTY3dXAMpAr_-R4XkdLsOAD1SKRj7yeHThQh8F3bp7Su5X8kY5kOEBcRjurPPSFRGX5oKSgMshQR00wO9DdNGOsncPoO-oLw
references:
- https://github.com/x-xx-xxx-xxxx/wy876-POC/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-pagesServlet%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5.md
- https://cn-sec.com/archives/2817523.html
- https://github.com/ahisec/nuclei-tps/blob/main/http/vulnerabilities/yonyou/yonyou-ufida-nc-pagesservlet-sqli.yaml
- https://cn-sec.com/archives/2820878.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-pagesServlet%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5.md
- https://github.com/NingXin2002/NC_sql
- https://cn-sec.com/archives/2820815.html
---

# 用友NC系统pagesServlet接口SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ka6kTY3dXAMpAr_-R4XkdLsOAD1SKRj7yeHThQh8F3bp7Su5X8kY5kOEBcRjurPPSFRGX5oKSgMshQR00wO9DdNGOsncPoO-oLw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：用友NC系统
- **收录日期**：2025-08-11 10:46:03
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/x-xx-xxx-xxxx/wy876-POC/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-pagesServlet%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5.md
- https://cn-sec.com/archives/2817523.html
- https://github.com/ahisec/nuclei-tps/blob/main/http/vulnerabilities/yonyou/yonyou-ufida-nc-pagesservlet-sqli.yaml
- https://cn-sec.com/archives/2820878.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-pagesServlet%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5.md
- https://github.com/NingXin2002/NC_sql
- https://cn-sec.com/archives/2820815.html
