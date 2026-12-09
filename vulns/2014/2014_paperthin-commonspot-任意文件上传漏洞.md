---
title: PaperThin CommonSpot 任意文件上传漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: ''
product: PaperThin CommonSpot
published: '2014-04-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/nECompMFHCqUnfjoQdYUQCrhZGVTVPVxUnjXTIan39BmPMU2poRnnBg2PzESe2wVe7-A2GDgukjxXILyyXRugFjQWiCjAYpi
references:
- https://nvd.nist.gov/vuln/detail/CVE-2014-2867
- https://cve.imfht.com/detail/CVE-2014-2867
- https://www.kb.cert.org/vuls/id/437385
- https://cve.imfht.com/detail/CVE-2014-2867?lang=en
- https://zone.ci/aliyun/ali_nonvd/268559.html
- https://www.tenablecloud.cn/plugins/nessus/73611
- https://cxsecurity.com/cveproduct/6351/commonspot_content_server/
- https://lyrie.ai/research/research/cve-2014-2867-paperthin-commonspot-content-server
- https://www.threatquarters.com/cves/CVE-2014-2867
---

# PaperThin CommonSpot 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/nECompMFHCqUnfjoQdYUQCrhZGVTVPVxUnjXTIan39BmPMU2poRnnBg2PzESe2wVe7-A2GDgukjxXILyyXRugFjQWiCjAYpi) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：PaperThin CommonSpot
- **收录日期**：2014-04-16
- **PoC 状态**：Not yet public

## 描述

PaperThin CommonSpot是美国PaperThin公司的一套专用于Web内容管理、Web体验管理和品牌管理等的数字营销网站内容管理系统。该系统支持即时发布内容、简化内容管理和搜索引擎优化等。 PaperThin CommonSpot 7.0.1及之前的版本和8.0.0至8.0.2版本中存在任意文件上传漏洞。远程攻击者可通过上传ColdFusion页面后，并访问该页面利用该漏洞执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2014-2867
- https://cve.imfht.com/detail/CVE-2014-2867
- https://www.kb.cert.org/vuls/id/437385
- https://cve.imfht.com/detail/CVE-2014-2867?lang=en
- https://zone.ci/aliyun/ali_nonvd/268559.html
- https://www.tenablecloud.cn/plugins/nessus/73611
- https://cxsecurity.com/cveproduct/6351/commonspot_content_server/
- https://lyrie.ai/research/research/cve-2014-2867-paperthin-commonspot-content-server
- https://www.threatquarters.com/cves/CVE-2014-2867
