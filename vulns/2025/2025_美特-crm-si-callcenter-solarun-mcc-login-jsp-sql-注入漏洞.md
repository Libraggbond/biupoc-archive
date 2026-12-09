---
title: 美特-crm /si/callcenter/solarun/mcc_login.jsp SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: 美特
product: 美特crm
published: '2025-01-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/t-jt8aKSyyEjunQpAqcL9gsgHxB8FGhwnpy0PBolN9B0fEef63z6V4n5ZLLZdh8YBvRlojqNeU4qGpJLinFUz0UIsaunYaytXJ56e_rqZep7UQR3cpfxWbc
references:
- https://mrxn.net/jswz/metasoft-mcc_login-workerid-sqli.html
- https://ddpoc.com/DVB-2025-8710.html
- https://cve.imfht.com/detail/CVE-2025-7873?lang=en
- https://mrxn.net/record/202501
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://cn-sec.com/archives/tag/crm/page/4
---

# 美特-crm /si/callcenter/solarun/mcc_login.jsp SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/t-jt8aKSyyEjunQpAqcL9gsgHxB8FGhwnpy0PBolN9B0fEef63z6V4n5ZLLZdh8YBvRlojqNeU4qGpJLinFUz0UIsaunYaytXJ56e_rqZep7UQR3cpfxWbc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：美特crm
- **收录日期**：2025-01-17
- **PoC 状态**：Not yet public

## 描述

美特-crm 是一款企业客户关系管理系统。该漏洞存在于 /si/callcenter/solarun/mcc_login.jsp 接口中，攻击者可以通过构造恶意的SQL语句注入参数 workerid，进而获取数据库中的敏感信息或执行任意SQL命令，可能导致数据泄露、篡改或系统控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/metasoft-mcc_login-workerid-sqli.html
- https://ddpoc.com/DVB-2025-8710.html
- https://cve.imfht.com/detail/CVE-2025-7873?lang=en
- https://mrxn.net/record/202501
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://cn-sec.com/archives/tag/crm/page/4
