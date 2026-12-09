---
title: 关于NC系统infid的sql注入漏洞的安全通告
cve: ''
severity: 高危
type: ''
vendor: 用友
product: infid
published: '2024-12-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/GEblaykWrDpBPAu3D5hL4CCrzSKpYluaWrwcXZLsU8yKAKygP-nsLV46FUW7woCbUuc27vsJxcR-wWyA8V0tiSzg2Evo_hBksZKUrJbG1g
references:
- https://www.scribd.com/document/870380103/2025-Attack-Defense-Vulnerability-List
- https://github.com/admin772/POC/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-warningDetailInfo%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ufida168.com/case_detail/5508.html
- https://mrxn.net/jswz/yonyou-ncc-uapws-service-IBapIOService-getBapTable-sqli.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-01110
- https://avd.aliyun.com/detail?id=AVD-2025-1792299
- https://www.ufida168.com/case_detail/2983.html
- https://www.ufida168.com/case_detail/4104.html
---

# 关于NC系统infid的sql注入漏洞的安全通告

> 数据来源：[BiuPoC](https://poc.biu.life/ti/GEblaykWrDpBPAu3D5hL4CCrzSKpYluaWrwcXZLsU8yKAKygP-nsLV46FUW7woCbUuc27vsJxcR-wWyA8V0tiSzg2Evo_hBksZKUrJbG1g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：infid
- **收录日期**：2024-12-18
- **PoC 状态**：Not yet public

## 描述

NC系统的infid参数存在sql注入问题，可窃取服务器敏感信息。<br>

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.scribd.com/document/870380103/2025-Attack-Defense-Vulnerability-List
- https://github.com/admin772/POC/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-warningDetailInfo%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ufida168.com/case_detail/5508.html
- https://mrxn.net/jswz/yonyou-ncc-uapws-service-IBapIOService-getBapTable-sqli.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-01110
- https://avd.aliyun.com/detail?id=AVD-2025-1792299
- https://www.ufida168.com/case_detail/2983.html
- https://www.ufida168.com/case_detail/4104.html
