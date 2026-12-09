---
title: 宏景 ehr /services/HrpService Huayu_peWageRecv XML 外部实体注入漏洞
cve: ''
severity: 高危
type: XML外部实体注入
vendor: 宏景
product: 宏景ehr
published: '2026-03-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Hh4eaIs0yl_CP-twVssi8YwL51u7jNkI92zlgXmr-NLjaraSZlDAhJgqz7FaDZVNpYH4nO9J4ZE7NLzOz9aH9VkMPIP3xoSCQ7StFqRmFPvwlyTp-Q0A8NoMipr8Gk9TQj13Ng
references:
- https://mrxn.net/jswz/hjsoft-services-HrpServices-XXE.html
- https://mrxn.net/jswz/hjsoft-HrpService-sqli.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://www.gm7.org/archives/32778
- https://github.com/Mr-xn/Penetration_Testing_POC/blob/master/README.md
- https://mrxn.net/jswz/hjsoft-DigestDownLoad-sqli.html
- https://buaq.net/go-341770.html
- https://mrxn.net/tag/XXE/page/2
- https://buaq.net/go-344965.html
---

# 宏景 ehr /services/HrpService Huayu_peWageRecv XML 外部实体注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Hh4eaIs0yl_CP-twVssi8YwL51u7jNkI92zlgXmr-NLjaraSZlDAhJgqz7FaDZVNpYH4nO9J4ZE7NLzOz9aH9VkMPIP3xoSCQ7StFqRmFPvwlyTp-Q0A8NoMipr8Gk9TQj13Ng) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：XML外部实体注入
- **影响产品**：宏景ehr
- **收录日期**：2026-03-13
- **PoC 状态**：Not yet public

## 描述

宏景 ehr 是一款人力资源管理系统，提供全面的人力资源管理解决方案。宏景 ehr 的 /services/HrpServices 接口 Huayu_peWageRecv 方法存在 XML 外部实体注入（XXE）漏洞，攻击者可以通过该漏洞读取服务器上的敏感文件或执行其他恶意操作，从而对系统的安全性造成威胁。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/hjsoft-services-HrpServices-XXE.html
- https://mrxn.net/jswz/hjsoft-HrpService-sqli.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://www.gm7.org/archives/32778
- https://github.com/Mr-xn/Penetration_Testing_POC/blob/master/README.md
- https://mrxn.net/jswz/hjsoft-DigestDownLoad-sqli.html
- https://buaq.net/go-341770.html
- https://mrxn.net/tag/XXE/page/2
- https://buaq.net/go-344965.html
