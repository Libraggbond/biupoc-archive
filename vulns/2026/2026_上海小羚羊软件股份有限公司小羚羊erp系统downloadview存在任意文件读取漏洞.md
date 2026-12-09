---
title: 上海小羚羊软件股份有限公司小羚羊ERP系统downloadView存在任意文件读取漏洞
cve: ''
severity: 中危
type: 任意文件读取
vendor: ''
product: ''
published: '2026-09-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/5y7xQrmMMc67kJKOV6YyV7IT0tCmPldRLOHyNiSx6j34cs1jJHthqORdQ1j9dM7mwMwGtMqCaTkGrbvMjpUGeJsP0rmclCQG3to1Rely_2uGN4I7yod_pIvlMfzHdDy2iDiRg5jWwu90IQo63tUqUAYkTbQW_D6oKA
references:
- https://www.ddpoc.com/DVB-2026-11727.html
---

# 上海小羚羊软件股份有限公司小羚羊ERP系统downloadView存在任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5y7xQrmMMc67kJKOV6YyV7IT0tCmPldRLOHyNiSx6j34cs1jJHthqORdQ1j9dM7mwMwGtMqCaTkGrbvMjpUGeJsP0rmclCQG3to1Rely_2uGN4I7yod_pIvlMfzHdDy2iDiRg5jWwu90IQo63tUqUAYkTbQW_D6oKA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：任意文件读取
- **收录日期**：2026-09-03
- **PoC 状态**：Not yet public

## 描述

上海小羚羊软件股份有限公司小羚羊ERP系统其downloadView接口存在字符串拼接，并且没有鉴权，导致任意文件读取，攻击者可以利用该漏洞获取服务器敏感信息，从而进一步利用。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2026-11727.html
