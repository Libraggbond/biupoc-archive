---
title: 明源云-ERP /Sldzkp/DZKP/MyPub_XMLHTTP.aspx SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 明源云
product: 明源云ERP
published: '2025-08-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ZKLWRd-eDfwMb3Autx5c1bWF4h8OFHdEiC6RmZ3cjwijnoh0kFTdGcZVrPTAegql60TksUNT814oNr41APksXm4T3GW5-OnZ4zswqlmiiP4vRwlCDKprEtM
references:
- https://www.wlaqsys.com/archives/12403
- https://github.com/plbplbp/loudong001/blob/main/%E6%98%8E%E6%BA%90%E4%BA%91/%E6%98%8E%E6%BA%90%E4%BA%91ERP%E6%8E%A5%E5%8F%A3VisitorWeb_XMLHTTP.aspx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.yingjikeji.cn/sys-nd/668.html
- https://www.cnblogs.com/0day-li/p/19007085
- https://www.ddpoc.com/poc/DVB-2023-4937.html
- https://cn-sec.com/archives/1960112.html
---

# 明源云-ERP /Sldzkp/DZKP/MyPub_XMLHTTP.aspx SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ZKLWRd-eDfwMb3Autx5c1bWF4h8OFHdEiC6RmZ3cjwijnoh0kFTdGcZVrPTAegql60TksUNT814oNr41APksXm4T3GW5-OnZ4zswqlmiiP4vRwlCDKprEtM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：明源云ERP
- **收录日期**：2025-08-21
- **PoC 状态**：Not yet public

## 描述

明源云ERP是一款广泛应用于房地产行业的企业资源计划管理系统。该漏洞存在于/Sldzkp/DZKP/MyPub_XMLHTTP.aspx接口中，攻击者可以通过构造恶意的SQL语句注入，获取数据库中的敏感信息，甚至可能导致数据库被完全控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.wlaqsys.com/archives/12403
- https://github.com/plbplbp/loudong001/blob/main/%E6%98%8E%E6%BA%90%E4%BA%91/%E6%98%8E%E6%BA%90%E4%BA%91ERP%E6%8E%A5%E5%8F%A3VisitorWeb_XMLHTTP.aspx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.yingjikeji.cn/sys-nd/668.html
- https://www.cnblogs.com/0day-li/p/19007085
- https://www.ddpoc.com/poc/DVB-2023-4937.html
- https://cn-sec.com/archives/1960112.html
