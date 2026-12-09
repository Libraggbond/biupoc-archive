---
title: 东胜物流软件 GetDetailList 存在SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 东胜
product: 东胜物流软件
published: '2026-03-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/pBBcoweubw3NHNOrwwrvbRoRZHiQUXMZ6lBtLdLezxlAnsvfLT6gxYzU_nKPrHLQ-8nXqILJrVly8evQx1X2B_JKPl5Bd-rDuYY8qfJtM8DvHw
references:
- https://mrxn.net/jswz/dongsheng-MsChDuiController-sqli.html
- https://www.gm7.org/archives/45693
- https://cn-sec.com/archives/5044128.html
- https://security.zone.ci/secarticles/wx/502276.html
- https://stemcellsclinical.com/vulnerability?page=3
---

# 东胜物流软件 GetDetailList 存在SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/pBBcoweubw3NHNOrwwrvbRoRZHiQUXMZ6lBtLdLezxlAnsvfLT6gxYzU_nKPrHLQ-8nXqILJrVly8evQx1X2B_JKPl5Bd-rDuYY8qfJtM8DvHw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：东胜物流软件
- **收录日期**：2026-03-12
- **PoC 状态**：Not yet public

## 描述

东胜物流软件 GetDetailList 存在SQL 注入漏洞，未经身份验证的远程攻击者除了可以利用SQL注入漏洞获取数据库中的信息（例如，管理员后台密码、站点的用户个人信息）之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/dongsheng-MsChDuiController-sqli.html
- https://www.gm7.org/archives/45693
- https://cn-sec.com/archives/5044128.html
- https://security.zone.ci/secarticles/wx/502276.html
- https://stemcellsclinical.com/vulnerability?page=3
