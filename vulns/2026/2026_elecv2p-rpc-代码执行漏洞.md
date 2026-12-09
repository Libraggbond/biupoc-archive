---
title: elecV2P /rpc 代码执行漏洞
cve: ''
severity: 高危
type: 代码执行
vendor: ''
product: elecV2P
published: '2026-04-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/QPGGER6i4WbouLWg9plgfagIT5DWkJ8-H9Dz-oRnw5LIvhckXctxT_Lo8Of6eXHNo9EQHqjUMg8
references:
- https://github.com/advisories/GHSA-j22f-5qx8-xp6w
- https://www.codeant.ai/vulnerability-database/cve-2026-5012
- https://www.sentinelone.com/vulnerability-database/cve-2026-5012/
- https://radar.offseq.com/threat/cve-2026-5012-os-command-injection-in-elecv2-elecv-a675e27e
- https://vuldb.com/vuln/353897
- https://cve.imfht.com/detail/CVE-2026-5012
- https://cve.scap.org.cn/vulnerability/VHN-363701
- https://db.gcve.eu/vuln/GHSA-J22F-5QX8-XP6W
---

# elecV2P /rpc 代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/QPGGER6i4WbouLWg9plgfagIT5DWkJ8-H9Dz-oRnw5LIvhckXctxT_Lo8Of6eXHNo9EQHqjUMg8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：代码执行
- **影响产品**：elecV2P
- **收录日期**：2026-04-10
- **PoC 状态**：Not yet public

## 描述

elecV2P 的/rpc接口存在未授权远程代码执行漏洞，攻击者无需身份认证，直接构造 POST 请求调用pm2run方法即可执行任意系统命令，可完全控制服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/advisories/GHSA-j22f-5qx8-xp6w
- https://www.codeant.ai/vulnerability-database/cve-2026-5012
- https://www.sentinelone.com/vulnerability-database/cve-2026-5012/
- https://radar.offseq.com/threat/cve-2026-5012-os-command-injection-in-elecv2-elecv-a675e27e
- https://vuldb.com/vuln/353897
- https://cve.imfht.com/detail/CVE-2026-5012
- https://cve.scap.org.cn/vulnerability/VHN-363701
- https://db.gcve.eu/vuln/GHSA-J22F-5QX8-XP6W
