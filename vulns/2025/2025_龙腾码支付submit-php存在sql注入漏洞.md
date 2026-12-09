---
title: 龙腾码支付submit.php存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 龙腾码支付
published: '2025-02-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/nmuiOKLVzOEhZcwpPeypwaGnVVzOsSIIZyZpcy10NjgCgVtcwLrc3HuX5r28MkrDLo2kbgDeNl1NU71p1AaIYre3sRHkpsorJA
references:
- https://ddpoc.com/DVB-2025-8833.html
- https://blog.csdn.net/2303_77176437/article/details/145578384
- https://www.gm7.org/archives/32778
- https://blog.csdn.net/2303_77176437/category_12825452.html
---

# 龙腾码支付submit.php存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/nmuiOKLVzOEhZcwpPeypwaGnVVzOsSIIZyZpcy10NjgCgVtcwLrc3HuX5r28MkrDLo2kbgDeNl1NU71p1AaIYre3sRHkpsorJA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：龙腾码支付
- **收录日期**：2025-02-22
- **PoC 状态**：Not yet public

## 描述

龙腾码支付,易支付是龙腾码支付,易支付网络科技有限公司旗下的免签约支付产品。龙腾码支付submit.php存在SQL注入漏洞，攻击者通过向应用程序的输入字段中注入恶意的SQL 语句，从而影响后台数据库的查询、更新或删除操作。该漏洞通常出现在 Web 应用程序中，特别是当应用程序没有正确验证和处理用户输入时，攻击者就能将恶意SQL 语句插入到原本预定的查询语句中，读取数据库铭感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://ddpoc.com/DVB-2025-8833.html
- https://blog.csdn.net/2303_77176437/article/details/145578384
- https://www.gm7.org/archives/32778
- https://blog.csdn.net/2303_77176437/category_12825452.html
