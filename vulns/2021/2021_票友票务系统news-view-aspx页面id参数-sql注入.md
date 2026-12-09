---
title: 票友票务系统news_view.aspx页面id参数-SQL注入
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 票友票务系统
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/CsJCNmQQ3ZxRV1z31QuLxKue9lVMCLNzt6-W5JX1s3Vl3TARb-SwIwEyLS9oZJ8RMlz1Uzxfs5RAq0iwfPk0BZiAP3E4GWsXM0wOOfoESEFApJY
references:
- https://www.ddpoc.com/DVB-2021-1360.html
---

# 票友票务系统news_view.aspx页面id参数-SQL注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/CsJCNmQQ3ZxRV1z31QuLxKue9lVMCLNzt6-W5JX1s3Vl3TARb-SwIwEyLS9oZJ8RMlz1Uzxfs5RAq0iwfPk0BZiAP3E4GWsXM0wOOfoESEFApJY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：票友票务系统
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】ERP 【漏洞描述】该产品/news_view.aspx文件id参数存在sql注入，会导致黑客可以直接执行SQL语句，从而控制整个服务器：获取数据、修改数据、删除数据等。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-1360.html
