---
title: 深信服DC数据中心管理系统 /src/sangforindex XML 外部实体注入漏洞
cve: ''
severity: 高危
type: XML外部实体注入
vendor: 深信服
product: Deepin Fussion DC Data Center Management System
published: '2026-06-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Nafjjn6dpLADQwAgcHaXhrEL7v1niohvoXqSACL_eFKjYYa8marvrhBiD1FsRNC70dlvbtUkQdDkhVsUFNfm1n-67b2ZQG_itV5ASwUG1cmrd4cegxLjsMbtOk-gSwEjY806I_0zYgCuwlZhyg
references:
- https://www.cnblogs.com/pursue-security/p/17666126.html
- https://www.sangfor.com.cn/sec_center/details/4acda0c2552c40ab8c489d6c1e899456
- https://stack.chaitin.com/vuldb/detail/c5416583-03c6-40f7-928e-9b36f567b641
- https://github.com/passwa11/2023Hvv_/blob/main/%E6%B7%B1%E4%BF%A1%E6%9C%8D%E6%95%B0%E6%8D%AE%E4%B8%AD%E5%BF%83%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%20XML%20%E5%AE%9E%E4%BD%93%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2025-8807.html
- https://www.cnblogs.com/1zzZ/p/17635721.html
- https://cn-sec.com/archives/2122794.html
- https://bbs.decoyit.com/thread-590-1-1.html
- https://rivers.chaitin.cn/vuldb/c5416583-03c6-40f7-928e-9b36f567b641
- https://www.vulncheck.com/advisories/sangfor-behavior-management-system-xml-external-entity-injection
- https://nvd.nist.gov/vuln/detail/CVE-2023-7307
- https://github.com/advisories/GHSA-ffx8-q4qj-8vmr
---

# 深信服DC数据中心管理系统 /src/sangforindex XML 外部实体注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Nafjjn6dpLADQwAgcHaXhrEL7v1niohvoXqSACL_eFKjYYa8marvrhBiD1FsRNC70dlvbtUkQdDkhVsUFNfm1n-67b2ZQG_itV5ASwUG1cmrd4cegxLjsMbtOk-gSwEjY806I_0zYgCuwlZhyg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：XML外部实体注入
- **影响产品**：Deepin Fussion DC Data Center Management System
- **收录日期**：2026-06-05
- **PoC 状态**：Not yet public

## 描述

深信服DC数据中心管理系统（Sangfor DC）是深信服科技股份有限公司推出的一款面向企业级用户的数据中心管理平台，提供数据中心资源管理、运维监控、故障处理等核心功能，广泛应用于政府、金融、能源等行业。深信服DC数据中心管理系统 /src/sangforindex 接口存在XML外部实体注入漏洞，攻击者可通过构造恶意XML请求获取服务器敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnblogs.com/pursue-security/p/17666126.html
- https://www.sangfor.com.cn/sec_center/details/4acda0c2552c40ab8c489d6c1e899456
- https://stack.chaitin.com/vuldb/detail/c5416583-03c6-40f7-928e-9b36f567b641
- https://github.com/passwa11/2023Hvv_/blob/main/%E6%B7%B1%E4%BF%A1%E6%9C%8D%E6%95%B0%E6%8D%AE%E4%B8%AD%E5%BF%83%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%20XML%20%E5%AE%9E%E4%BD%93%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2025-8807.html
- https://www.cnblogs.com/1zzZ/p/17635721.html
- https://cn-sec.com/archives/2122794.html
- https://bbs.decoyit.com/thread-590-1-1.html
- https://rivers.chaitin.cn/vuldb/c5416583-03c6-40f7-928e-9b36f567b641
- https://www.vulncheck.com/advisories/sangfor-behavior-management-system-xml-external-entity-injection
- https://nvd.nist.gov/vuln/detail/CVE-2023-7307
- https://github.com/advisories/GHSA-ffx8-q4qj-8vmr
