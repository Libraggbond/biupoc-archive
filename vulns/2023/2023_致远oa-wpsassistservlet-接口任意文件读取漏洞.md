---
title: 致远OA /wpsAssistServlet 接口任意文件读取漏洞
cve: ''
severity: 中危
type: 文件读取
vendor: 致远
product: 致远OA
published: '2023-10-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/10tiArFb3rHROMb30QxD68-xzdwcOGZYDD--pY5n7RghELdAg9501xSoyHX4vrxQ8uNHKb3q2-D112sXh_6IjKth3EJJ2hPnZJcExQjpAjsWUQcl
references:
- https://stack.chaitin.com/vuldb/detail/0a34d106-a0e1-4076-b3b2-9f589f922d61
---

# 致远OA /wpsAssistServlet 接口任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/10tiArFb3rHROMb30QxD68-xzdwcOGZYDD--pY5n7RghELdAg9501xSoyHX4vrxQ8uNHKb3q2-D112sXh_6IjKth3EJJ2hPnZJcExQjpAjsWUQcl) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：文件读取
- **影响产品**：致远OA
- **收录日期**：2023-10-30
- **PoC 状态**：Not yet public

## 描述

其中致远OA wpsAssistServlet调用WPS 进行文件写入时未对文件安全性进行校验，导致任意读取。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/0a34d106-a0e1-4076-b3b2-9f589f922d61
