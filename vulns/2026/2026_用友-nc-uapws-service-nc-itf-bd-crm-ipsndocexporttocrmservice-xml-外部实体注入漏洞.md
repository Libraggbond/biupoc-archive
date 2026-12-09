---
title: 用友 NC /uapws/service/nc.itf.bd.crm.IPsndocExportToCrmService XML 外部实体注入漏洞
cve: ''
severity: 高危
type: XML外部实体注入
vendor: 用友
product: 用友NC
published: '2026-04-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Q--lMzD7JgoRSdMYoH3PwzRjHy-gLZHvTprB95-3A0khhI-77YHbaqYUcjTGR3gIepp-pqJ-smKxEFEDIBO0tvlHI9JtY3SBGF052-BoTSFQVW3YAO14C4Sh7uOTyprfm7NaHoCvoQ1LoAMFGKVcvC9Ti-Y
references:
- https://cn-sec.com/archives/2841467.html
- https://qkl.seebug.org/vuldb/ssvid-93396
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%20NC%20uapws%20wsdl%20XXE%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-6619.html
- https://wy.zone.ci/bug_detail.php?wybug_id=wooyun-2016-0197897
- http://wooyun.2xss.cc/bug_detail.php?wybug_id=wooyun-2016-0197897
---

# 用友 NC /uapws/service/nc.itf.bd.crm.IPsndocExportToCrmService XML 外部实体注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Q--lMzD7JgoRSdMYoH3PwzRjHy-gLZHvTprB95-3A0khhI-77YHbaqYUcjTGR3gIepp-pqJ-smKxEFEDIBO0tvlHI9JtY3SBGF052-BoTSFQVW3YAO14C4Sh7uOTyprfm7NaHoCvoQ1LoAMFGKVcvC9Ti-Y) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：XML外部实体注入
- **影响产品**：用友NC
- **收录日期**：2026-04-24
- **PoC 状态**：Not yet public

## 描述

用友 NC 大型企业数字化平台，深度应用新一代数字智能技术，打造开放、互联、融合、智能的一体化平台，聚焦数智化管理、数智化经营、数智化商业等三大企业数智化转型战略方向，提供涵盖数字营销、财务共享、全球司库、智能制造、敏捷供应链、人才管理、智慧协同等18大解决方案，帮助大型企业全面落地数智化。用友 NC 存在 XML 外部实体注入漏洞，该漏洞存在于 /uapws/service/nc.itf.bd.crm.IPsndocExportToCrmService 接口中，攻击者可以通过上传恶意文件（如包含XXE攻击的XML文件）来利用该漏洞，可能导致服务器敏感信息泄露或进一步的安全风险。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/2841467.html
- https://qkl.seebug.org/vuldb/ssvid-93396
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%20NC%20uapws%20wsdl%20XXE%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-6619.html
- https://wy.zone.ci/bug_detail.php?wybug_id=wooyun-2016-0197897
- http://wooyun.2xss.cc/bug_detail.php?wybug_id=wooyun-2016-0197897
