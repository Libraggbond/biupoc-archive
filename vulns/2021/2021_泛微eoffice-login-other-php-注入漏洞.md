---
title: 泛微eoffice login_other.php 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 泛微
product: 泛微eoffice
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/1aM8KOCr-gq3Ysd_752MZA03AxhlzD8981--DPIt93YnJzv04vE1mn5HSFieGIQ-smFWcyoRmAC2ZixBV-InZOj9HeE9
references:
- https://www.ddpoc.com/DVB-2021-2203.html
---

# 泛微eoffice login_other.php 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1aM8KOCr-gq3Ysd_752MZA03AxhlzD8981--DPIt93YnJzv04vE1mn5HSFieGIQ-smFWcyoRmAC2ZixBV-InZOj9HeE9) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：泛微eoffice
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

泛微e-office是泛微公司面向中小型组织推出的OA产品,简单易用高效,部署快、投资少。提供免费试用体验。login_other.php文件auth参数存在sql注入，黑客可以利用该注入点获取数据库敏感信息，由于泛微E-Office数据库用户默认为root，可以直接Getshell

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2203.html
