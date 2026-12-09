---
title: 用友NC IBapIOService 接口存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 用友
product: 用友NC
published: '2023-10-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/y40na0wFyNlMO_5Q71ojF9-6dUXAi2yLXWcTkmbU9ny2uvH_npbWEEUqzwfS0MT-Ya-1JF3uux4LX3mgXcAU_gUHs8_PCE-do3cvz5w
references:
- https://mrxn.net/jswz/yonyou-ncc-uapws-service-IBapIOService-getBapTable-sqli.html
- https://stack.chaitin.com/poc/detail/3634
- https://cn-sec.com/archives/4511710.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-49423
- https://cn-sec.com/archives/2577035.html
---

# 用友NC IBapIOService 接口存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/y40na0wFyNlMO_5Q71ojF9-6dUXAi2yLXWcTkmbU9ny2uvH_npbWEEUqzwfS0MT-Ya-1JF3uux4LX3mgXcAU_gUHs8_PCE-do3cvz5w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：用友NC
- **收录日期**：2023-10-11
- **PoC 状态**：Not yet public

## 描述

用友NCCloud IBapIOService 接口存在SQL注入漏洞，攻击者利用此漏洞可以获取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/yonyou-ncc-uapws-service-IBapIOService-getBapTable-sqli.html
- https://stack.chaitin.com/poc/detail/3634
- https://cn-sec.com/archives/4511710.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-49423
- https://cn-sec.com/archives/2577035.html
