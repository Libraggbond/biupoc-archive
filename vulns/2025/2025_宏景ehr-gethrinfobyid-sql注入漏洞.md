---
title: 宏景eHR getHrInfoByID SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 宏景
product: 宏景eHR
published: '2025-06-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/DTyqLDblxcuBchNVCt_I4qqFbXCizBRrmUgmrYQwFk_3kcqqGJL-9l02uIMbsgTYX_NWTtvkE2x97WwCKe81_XoI
references:
- https://www.ddpoc.com/DVB-2025-9435.html
- https://mrxn.net/jswz/hjsoft-HrpService-sqli.html
- https://www.gm7.org/archives/32778
- https://www.ddpoc.com/DVB-2025-9384.html
- https://ddpoc.com/DVB-2026-11134.html
- https://buaq.net/go-343624.html
---

# 宏景eHR getHrInfoByID SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/DTyqLDblxcuBchNVCt_I4qqFbXCizBRrmUgmrYQwFk_3kcqqGJL-9l02uIMbsgTYX_NWTtvkE2x97WwCKe81_XoI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：宏景eHR
- **收录日期**：2025-06-19
- **PoC 状态**：Not yet public

## 描述

宏景eHR的 getHrInfoByID方法处存在SQL注入漏洞，未经过身份认证的远程攻击者可利用此漏洞执行任意SQL指令，从而窃取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2025-9435.html
- https://mrxn.net/jswz/hjsoft-HrpService-sqli.html
- https://www.gm7.org/archives/32778
- https://www.ddpoc.com/DVB-2025-9384.html
- https://ddpoc.com/DVB-2026-11134.html
- https://buaq.net/go-343624.html
