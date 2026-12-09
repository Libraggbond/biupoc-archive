---
title: 天锐绿盾审批系统 /trwfe/service/../invoker/findTenantPage.do SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入,盲注
vendor: 天锐绿盾
product: 天锐绿盾审批系统
published: '2025-11-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/e_LSZQxUcgQlHl0RiH7V2KwAzQ7QrlrROMdT2Lk6_RDsHpTOGdH2oVpAK4hccti2HtILldjCiIG4LCgS_RP8i2uxcUnKsYLF-8cHCX5edRWE4u0ew-ABwBO4cuxx5hMP2_-UWBT30na8kmjA1BHNgA
references:
- https://mrxn.net/jswz/trwfe-findTenantPage-sqli.html
- https://www.gm7.org/archives/48561
- https://avd.aliyun.com/detail?id=AVD-2025-11311
- https://nvd.nist.gov/vuln/detail/CVE-2025-11311
- https://www.this-is-y.top/2025/09/02/%E5%A4%A9%E9%94%90%E7%BB%BF%E7%9B%BE%E5%AE%A1%E6%89%B9%E7%B3%BB%E7%BB%9F/
- https://cve.imfht.com/detail/CVE-2025-11311
- https://mrxn.net/tag/%E4%BB%A3%E7%A0%81%E5%AE%A1%E8%AE%A1/page/8
---

# 天锐绿盾审批系统 /trwfe/service/../invoker/findTenantPage.do SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/e_LSZQxUcgQlHl0RiH7V2KwAzQ7QrlrROMdT2Lk6_RDsHpTOGdH2oVpAK4hccti2HtILldjCiIG4LCgS_RP8i2uxcUnKsYLF-8cHCX5edRWE4u0ew-ABwBO4cuxx5hMP2_-UWBT30na8kmjA1BHNgA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入,盲注
- **影响产品**：天锐绿盾审批系统
- **收录日期**：2025-11-28
- **PoC 状态**：Not yet public

## 描述

天锐绿盾审批系统是一款专注于企业数据安全与合规管理的智能审批平台，深度融合文档加密、权限管控与流程自动化，为企业提供从文件创建、流转到归档的全生命周期安全管控。天锐绿盾审批系统 /trwfe/login.jsp/.%2e/role/findRolePage.do 接口存在SQL注入漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/trwfe-findTenantPage-sqli.html
- https://www.gm7.org/archives/48561
- https://avd.aliyun.com/detail?id=AVD-2025-11311
- https://nvd.nist.gov/vuln/detail/CVE-2025-11311
- https://www.this-is-y.top/2025/09/02/%E5%A4%A9%E9%94%90%E7%BB%BF%E7%9B%BE%E5%AE%A1%E6%89%B9%E7%B3%BB%E7%BB%9F/
- https://cve.imfht.com/detail/CVE-2025-11311
- https://mrxn.net/tag/%E4%BB%A3%E7%A0%81%E5%AE%A1%E8%AE%A1/page/8
