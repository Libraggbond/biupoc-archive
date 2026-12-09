---
title: 孚盟云CRM upload.ashx 存在SQL注入
cve: ''
severity: 高危
type: SQL注入
vendor: 孚盟云
product: 孚盟云CRM
published: '2025-08-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/qE2MVKJfyS7jJ0Vq8c9b00yDeiHxE4r9wLmhVwkhzxvRi78Eq4FSUMysFBl3lMDZy_5QYfAStrPDHZSqyDUUkGmJCg
references:
- https://mrxn.net/jswz/fumacrm-upload-sqli.html
- https://www.wlaqsys.com/archives/12036
- https://mrxn.net/tag/sql%E6%B3%A8%E5%85%A5
- https://blog.csdn.net/qq_41904294/article/details/135708887
- https://mrxn.net/jswz/page/5
---

# 孚盟云CRM upload.ashx 存在SQL注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/qE2MVKJfyS7jJ0Vq8c9b00yDeiHxE4r9wLmhVwkhzxvRi78Eq4FSUMysFBl3lMDZy_5QYfAStrPDHZSqyDUUkGmJCg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：孚盟云CRM
- **收录日期**：2025-08-28
- **PoC 状态**：Not yet public

## 描述

孚盟云CRM upload.ashx 接口处头部存在SQL注入，攻击者可构造恶意请求获取敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/fumacrm-upload-sqli.html
- https://www.wlaqsys.com/archives/12036
- https://mrxn.net/tag/sql%E6%B3%A8%E5%85%A5
- https://blog.csdn.net/qq_41904294/article/details/135708887
- https://mrxn.net/jswz/page/5
