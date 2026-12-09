---
title: metaBase reset_password 接口存在sql注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: ''
product: ''
published: '2026-08-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/lo6IdYf58oIA1pdvHTCHXSEyFa6EWzhI30tWq7NcAQtrCVX2WMhk9nTr3jR82EeSviGE5vk4PM43_aqKIgyfjlNtd_OS79UUXi424Vwo
references:
- https://www.ddpoc.com/DVB-2026-11588.html
---

# metaBase reset_password 接口存在sql注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/lo6IdYf58oIA1pdvHTCHXSEyFa6EWzhI30tWq7NcAQtrCVX2WMhk9nTr3jR82EeSviGE5vk4PM43_aqKIgyfjlNtd_OS79UUXi424Vwo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **收录日期**：2026-08-12
- **PoC 状态**：Not yet public

## 描述

未经身份认证的远程攻击者可通过公开接口注入任意 SQL 语句，进一步获取 Metabase 实例管理员权限，导致配置篡改

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2026-11588.html
