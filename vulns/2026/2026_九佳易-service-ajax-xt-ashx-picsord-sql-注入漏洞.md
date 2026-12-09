---
title: 九佳易 /Service/Ajax_XT.ashx PicSord SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: ''
product: 九佳易
published: '2026-03-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/hEDps2tn9N8Lio7bZf8qomheUD9c9h0HX1KpUk-PSxKJREdg_-m_RtTC5LzWpb0QD3fLDBAyblhz-3BaqYgPYCaey3F-DDFCHER_1iZPDGaTAQE
references:
- https://mrxn.net/jswz/a8erp-Ajax_XT-sqli.html
- https://stemcellsclinical.com/vulnerability?page=3
---

# 九佳易 /Service/Ajax_XT.ashx PicSord SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/hEDps2tn9N8Lio7bZf8qomheUD9c9h0HX1KpUk-PSxKJREdg_-m_RtTC5LzWpb0QD3fLDBAyblhz-3BaqYgPYCaey3F-DDFCHER_1iZPDGaTAQE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：九佳易
- **收录日期**：2026-03-09
- **PoC 状态**：Not yet public

## 描述

九佳易系统的 /Service/Ajax_XT.ashx PicSord 接口存在 SQL 注入漏洞。该接口在处理 数据时未进行有效的输入校验与参数化绑定，攻击者可以通过构造恶意 SQL 查询（如注入 '-1/convert(int,(char(126)+char(77)+char(110)+char(126)))--）来执行任意数据库操作，造成信息泄露或数据库破坏。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/a8erp-Ajax_XT-sqli.html
- https://stemcellsclinical.com/vulnerability?page=3
