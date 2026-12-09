---
title: 泛微e-cology9 FormmodeFieldBrowserServlet SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 泛微
product: 泛微e-cology9
published: '2024-09-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/-epd7hLhxBqeo_J0E6xzjN66jyeprT1W6aAv6Y5nB_-lOK6QhCDcX4Ws6auK2snJYOa6gfa5-RKNPR4jM7LlCMW5Vv11aGo63E7-V3zaqKA7hfCOxGc
references:
- https://stack.chaitin.com/vuldb/detail/e7f769f7-8b08-44e2-8a79-5b9eb65d31f6
---

# 泛微e-cology9 FormmodeFieldBrowserServlet SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-epd7hLhxBqeo_J0E6xzjN66jyeprT1W6aAv6Y5nB_-lOK6QhCDcX4Ws6auK2snJYOa6gfa5-RKNPR4jM7LlCMW5Vv11aGo63E7-V3zaqKA7hfCOxGc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：泛微e-cology9
- **收录日期**：2024-09-25
- **PoC 状态**：Not yet public

## 描述

该漏洞存在于泛微e-cology的/weaver/weaver.formmode.setup.FormmodeFieldBrowserServlet接口，该接口接收用户请求参数，当action为select时，接收用户传递过来的type参数，直接拼接进行SQL语句执行，从而导致SQL注入漏洞。攻击者可利用该漏洞获取数据库敏感信息以及服务器控制权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/e7f769f7-8b08-44e2-8a79-5b9eb65d31f6
