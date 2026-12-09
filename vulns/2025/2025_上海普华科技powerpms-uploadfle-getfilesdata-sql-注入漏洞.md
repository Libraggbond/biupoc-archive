---
title: 上海普华科技PowerPMS /UploadFle/GetFilesData SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,盲注,HW-2025
vendor: ''
product: 上海普华科技PowerPMS
published: '2025-12-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/1W_cQh4TfnODaW42WTn3AWkqWqdggQl3sPT7nNhu8gJT2v4CZE6Hw_k7dMs4kmAsxAryS0MfZzriX1ks7nHtqGct1MIKyhkbnTSnI1Xa6V-nB63Ph38Ecov0HPXgYg
references:
- https://mrxn.net/jswz/powerpms-UploadFle-GetFilesData-sqli.html
- https://www.cnvd.org.cn/patchInfo/show/788921
- https://ddpoc.com/DVB-2025-8773.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-31277
- https://ddpoc.com/DVB-2024-7814.html
- https://mrxn.net/jswz/powerpms-File-sqli.html
---

# 上海普华科技PowerPMS /UploadFle/GetFilesData SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1W_cQh4TfnODaW42WTn3AWkqWqdggQl3sPT7nNhu8gJT2v4CZE6Hw_k7dMs4kmAsxAryS0MfZzriX1ks7nHtqGct1MIKyhkbnTSnI1Xa6V-nB63Ph38Ecov0HPXgYg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,盲注,HW-2025
- **影响产品**：上海普华科技PowerPMS
- **收录日期**：2025-12-12
- **PoC 状态**：Not yet public

## 描述

上海普华科技PowerPMS系统的/UploadFle/GetFilesData接口存在SQL时间盲注漏洞，攻击者可通过构造恶意EpsProjId参数注入SQL语句，利用WAITFOR DELAY实现时间延迟，获取数据库敏感信息，进一步可能导致系统被入侵控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/powerpms-UploadFle-GetFilesData-sqli.html
- https://www.cnvd.org.cn/patchInfo/show/788921
- https://ddpoc.com/DVB-2025-8773.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-31277
- https://ddpoc.com/DVB-2024-7814.html
- https://mrxn.net/jswz/powerpms-File-sqli.html
