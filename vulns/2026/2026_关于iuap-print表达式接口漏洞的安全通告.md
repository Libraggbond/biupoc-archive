---
title: 关于iuap-print表达式接口漏洞的安全通告
cve: ''
severity: 高危
type: ''
vendor: ''
product: iuap-print
published: '2026-09-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/MJDacgHtDje5g02OA95u20aWBQnI2nAsdvU0NSCjlb8B_8kytIJww5M01ix-AUoBcTJVUJJvFtYv-u9-NXJG0pRHm0pvc2Ck_XdI_w095Q
references:
- https://security.yonyou.com/#/noticeInfo?id=
---

# 关于iuap-print表达式接口漏洞的安全通告

> 数据来源：[BiuPoC](https://poc.biu.life/ti/MJDacgHtDje5g02OA95u20aWBQnI2nAsdvU0NSCjlb8B_8kytIJww5M01ix-AUoBcTJVUJJvFtYv-u9-NXJG0pRHm0pvc2Ck_XdI_w095Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：iuap-print
- **收录日期**：2026-09-14
- **PoC 状态**：Not yet public

## 描述

用友YonBIP的rest/formula/execute接口存在spel表达式注入漏洞，漏洞源于execute接口接收前端传入的&nbsp;JSON&nbsp;表达式，解析后执行一个系统的spel表达式引擎，并返回执行结果。由于在spel表达式解析的过程中没有对前台参数进行有效的安全校验，导致攻击者可以通过精心构造的payload执行任意代码，获取目标服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://security.yonyou.com/#/noticeInfo?id=
