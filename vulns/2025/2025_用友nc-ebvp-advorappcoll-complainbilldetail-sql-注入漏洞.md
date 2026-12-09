---
title: 用友NC /ebvp/advorappcoll/complainbilldetail SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入,两高一弱2025,盲注
vendor: 用友
product: 用友NC
published: '2025-08-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/KoCMFvTm8MtJQslXONStqpim058PezY0C_f0YEpkRCyLz-jG_ugGVvI-9KJ6D5-o0seGL_l985JyaJ40szxxk6RSYcXHc4P8U8CWOp80VH9hwXMgS1ywNA
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-complainbilldetail%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/yonyou-nc-advorappcoll-complainjudge-pk_complaint-sqli.html
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC%E7%B3%BB%E7%BB%9Fcomplainjudge%E6%8E%A5%E5%8F%A3SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E(XVE-2024-19043).md
- https://github.com/ahisec/nuclei-tps/blob/main/http/vulnerabilities/yonyou/yonyou-nc-complainbilldetail-sqli.yaml
- https://cn-sec.com/archives/2790712.html
- https://cn-sec.com/archives/3015446.html
---

# 用友NC /ebvp/advorappcoll/complainbilldetail SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/KoCMFvTm8MtJQslXONStqpim058PezY0C_f0YEpkRCyLz-jG_ugGVvI-9KJ6D5-o0seGL_l985JyaJ40szxxk6RSYcXHc4P8U8CWOp80VH9hwXMgS1ywNA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入,两高一弱2025,盲注
- **影响产品**：用友NC
- **收录日期**：2025-08-08
- **PoC 状态**：Not yet public

## 描述

用友NC是一款企业管理软件，提供全面的企业资源计划（ERP）解决方案。用友NC的 /ebvp/advorappcoll/complainbilldetail 接口存在SQL注入漏洞，攻击者可以通过该漏洞向数据库发送恶意SQL语句，从而获取敏感数据或对数据库进行未授权操作。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-complainbilldetail%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/yonyou-nc-advorappcoll-complainjudge-pk_complaint-sqli.html
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC%E7%B3%BB%E7%BB%9Fcomplainjudge%E6%8E%A5%E5%8F%A3SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E(XVE-2024-19043).md
- https://github.com/ahisec/nuclei-tps/blob/main/http/vulnerabilities/yonyou/yonyou-nc-complainbilldetail-sqli.yaml
- https://cn-sec.com/archives/2790712.html
- https://cn-sec.com/archives/3015446.html
