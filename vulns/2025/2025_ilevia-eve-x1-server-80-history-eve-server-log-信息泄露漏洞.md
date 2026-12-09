---
title: Ilevia EVE X1 Server /80-history/eve-server.log 信息泄露漏洞
cve: ''
severity: 中危
type: 信息泄露
vendor: ''
product: Ilevia EVE X1 Server
published: '2025-08-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/wSnTShF7Lbzl19Lhyw3GkpQpgiK92rjjfv2aBEcmCbZXFc6r_n6U706zrUxbCpxWj5BIQPGkCK-6Pw7nLg9XWbYq31zMJkGrzAlAtQWTyWZh1bPP297lSg
references:
- https://sploitus.com/exploit?id=ZSL-2025-5957
- https://www.vulncheck.com/advisories/ilevia-eve-x1-server-credentials-leak-through-log-disclosure
- https://github.com/iSee857/ilevia-EVE-X1-Server
- https://zerodai.com/zh/news/ilevia-eve-x1-server-ptjo9i
- https://www.gm7.org/archives/68804
---

# Ilevia EVE X1 Server /80-history/eve-server.log 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wSnTShF7Lbzl19Lhyw3GkpQpgiK92rjjfv2aBEcmCbZXFc6r_n6U706zrUxbCpxWj5BIQPGkCK-6Pw7nLg9XWbYq31zMJkGrzAlAtQWTyWZh1bPP297lSg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：信息泄露
- **影响产品**：Ilevia EVE X1 Server
- **收录日期**：2025-08-29
- **PoC 状态**：Not yet public

## 描述

When an attacker accesses the /80-history/eve-server.log path, it leads to the disclosure of the eve-server.log file content, resulting in information leakage.

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://sploitus.com/exploit?id=ZSL-2025-5957
- https://www.vulncheck.com/advisories/ilevia-eve-x1-server-credentials-leak-through-log-disclosure
- https://github.com/iSee857/ilevia-EVE-X1-Server
- https://zerodai.com/zh/news/ilevia-eve-x1-server-ptjo9i
- https://www.gm7.org/archives/68804
