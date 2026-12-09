---
title: Saturn /console/dashboard/domainCount SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: ''
product: Saturn
published: '2026-01-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/f8Xkiy_zjrSVyjU5GKNBSPgL7wnwI4-PffpIG9pfOITuy_updx0ykJHkD-_KHWU8d2flSxQyZzrO6-CXRsDFQsfsmEOfkLvb9o21rNftzg
references:
- https://github.com/vipshop/Saturn/issues/799
- https://github.com/advisories/GHSA-49v8-p6mm-3pfj
- https://advisories.gitlab.com/maven/com.vip.saturn/saturn-console/CVE-2025-29085/
- https://pentest-tools.com/vulnerabilities-exploits/vipshop-saturn-console-351-sql-injection-via-clusterkey-component_26967
- https://cve.imfht.com/poc_detail/62629aaf2a5c4c8f3db69e3dd8fb4747eddf4426
---

# Saturn /console/dashboard/domainCount SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/f8Xkiy_zjrSVyjU5GKNBSPgL7wnwI4-PffpIG9pfOITuy_updx0ykJHkD-_KHWU8d2flSxQyZzrO6-CXRsDFQsfsmEOfkLvb9o21rNftzg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：Saturn
- **收录日期**：2026-01-09
- **PoC 状态**：Not yet public

## 描述

Saturn 系统中，/console/dashboard/domainCount 接口存在 SQL 注入漏洞，该接口在处理用户输入参数时未进行充分的校验和参数化处理，攻击者可通过构造恶意 SQL 语句注入后端数据库查询，从而非法获取或操作数据库数据

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/vipshop/Saturn/issues/799
- https://github.com/advisories/GHSA-49v8-p6mm-3pfj
- https://advisories.gitlab.com/maven/com.vip.saturn/saturn-console/CVE-2025-29085/
- https://pentest-tools.com/vulnerabilities-exploits/vipshop-saturn-console-351-sql-injection-via-clusterkey-component_26967
- https://cve.imfht.com/poc_detail/62629aaf2a5c4c8f3db69e3dd8fb4747eddf4426
