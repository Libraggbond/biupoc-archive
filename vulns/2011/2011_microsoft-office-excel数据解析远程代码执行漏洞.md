---
title: Microsoft Office Excel数据解析远程代码执行漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: microsoft
product: Microsoft Office Excel
published: '2011-09-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/sq6Tv-c1RkLWjm6_3vXfWlS_7W-ItDVaHNEWBme7qGGk8Ofs55iv4wzt4Ldb_CuKTGbhmV2mTV_UUX8-K-MkUxP8ckZmzAsOYM3M_K5jYIR8JkHugw
references:
- https://www.h3c.com/cn/d_201807/1092981_30003_0.htm
- https://www.gdust.edu.cn/jszx/wlaq1/xxtb/index.aspx?id=170
- https://www.secrss.com/articles/3332
- https://itec.tsyzh.edu.cn/info/1005/1097.htm
- https://avd.aliyun.com/detail?id=AVD-2022-29109
- https://www.sentinelone.com/vulnerability-database/cve-2020-17064/
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2014/ms14-083
- https://nvd.nist.gov/vuln/detail/cve-2019-1111
- https://www.sentinelone.com/vulnerability-database/cve-2022-21841/
- https://windowsforum.com/threads/understanding-and-mitigating-cve-2025-32704-a-critical-excel-vulnerability.366063/
---

# Microsoft Office Excel数据解析远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/sq6Tv-c1RkLWjm6_3vXfWlS_7W-ItDVaHNEWBme7qGGk8Ofs55iv4wzt4Ldb_CuKTGbhmV2mTV_UUX8-K-MkUxP8ckZmzAsOYM3M_K5jYIR8JkHugw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：Microsoft Office Excel
- **收录日期**：2011-09-15
- **PoC 状态**：Not yet public

## 描述

Microsoft Office Excel是Office套件中的电子表格工具。 Microsoft Office Excel在解析未明数据时存在代码执行漏洞。远程攻击者可借助特制的Excel文件执行任意代码，可随后安装程序；查看、更改或删除数据；或者创建拥有完全用户权限的新帐户。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.h3c.com/cn/d_201807/1092981_30003_0.htm
- https://www.gdust.edu.cn/jszx/wlaq1/xxtb/index.aspx?id=170
- https://www.secrss.com/articles/3332
- https://itec.tsyzh.edu.cn/info/1005/1097.htm
- https://avd.aliyun.com/detail?id=AVD-2022-29109
- https://www.sentinelone.com/vulnerability-database/cve-2020-17064/
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2014/ms14-083
- https://nvd.nist.gov/vuln/detail/cve-2019-1111
- https://www.sentinelone.com/vulnerability-database/cve-2022-21841/
- https://windowsforum.com/threads/understanding-and-mitigating-cve-2025-32704-a-critical-excel-vulnerability.366063/
