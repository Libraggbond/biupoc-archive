---
title: 金和OA jc6 portalwb-data-source!getTemplateOpt.action SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 金和
product: 金和OA
published: '2025-05-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/0sOzAaG4IPg1qsqVhy634n2zkJaQnkE6CkXNpj_aCo4hY-Irvt7XlN4lhcv_YVLSZqvYCwo_B7xYirh5H6G0OdnvdmPAnkpd5fYuktDfLz6odduLuHA_yY0fux0cQnik
references:
- https://cn-sec.com/archives/4044172.html
- https://cn-sec.com/archives/4085285.html
- https://github.com/adysec/POC/blob/main/wpoc/%E9%87%91%E5%92%8COA/%E9%87%91%E5%92%8COA%20jc6%20clobfield%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
---

# 金和OA jc6 portalwb-data-source!getTemplateOpt.action SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/0sOzAaG4IPg1qsqVhy634n2zkJaQnkE6CkXNpj_aCo4hY-Irvt7XlN4lhcv_YVLSZqvYCwo_B7xYirh5H6G0OdnvdmPAnkpd5fYuktDfLz6odduLuHA_yY0fux0cQnik) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：金和OA
- **收录日期**：2025-05-13
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/4044172.html
- https://cn-sec.com/archives/4085285.html
- https://github.com/adysec/POC/blob/main/wpoc/%E9%87%91%E5%92%8COA/%E9%87%91%E5%92%8COA%20jc6%20clobfield%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
