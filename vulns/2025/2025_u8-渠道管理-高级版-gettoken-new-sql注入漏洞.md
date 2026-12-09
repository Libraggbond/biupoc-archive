---
title: U8+渠道管理(高级版) gettoken_new SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 用友
product: U8+渠道管理(高级版)
published: '2025-08-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/VMDIWn6jKfl6pRz6m6gC7PRc8qiJGxPptq3WWFf96VdJbndHUs65GSy-wO_egUC4xP2eUhCge9_I1zgmOKldsil70lyycAgIwI9ex5L8O4mDRA
references:
- https://mrxn.net/jswz/yonyou-api-gettoken_new-sqli.html
- https://ddpoc.com/DVB-2025-9947.html
- https://mrxn.net/tag/%E7%94%A8%E5%8F%8B
- https://mrxn.net/jswz/page/14
- https://www.gm7.org/archives/32778
---

# U8+渠道管理(高级版) gettoken_new SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VMDIWn6jKfl6pRz6m6gC7PRc8qiJGxPptq3WWFf96VdJbndHUs65GSy-wO_egUC4xP2eUhCge9_I1zgmOKldsil70lyycAgIwI9ex5L8O4mDRA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：U8+渠道管理(高级版)
- **收录日期**：2025-08-19
- **PoC 状态**：Not yet public

## 描述

在U8+渠道管理（高级版）模块中，gettoken_new接口存在SQL注入漏洞。该漏洞是由于页面在处理用户输入的参数时，未对输入内容进行充分过滤与安全校验，攻击者可构造恶意SQL语句，通过HTTP请求注入至后端数据库查询中。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/yonyou-api-gettoken_new-sqli.html
- https://ddpoc.com/DVB-2025-9947.html
- https://mrxn.net/tag/%E7%94%A8%E5%8F%8B
- https://mrxn.net/jswz/page/14
- https://www.gm7.org/archives/32778
