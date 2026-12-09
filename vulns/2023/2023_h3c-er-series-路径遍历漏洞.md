---
title: H3C ER Series 路径遍历漏洞
cve: ''
severity: 中危
type: 路径遍历
vendor: ''
product: H3C ER Series
published: '2023-09-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/fSsivRbyFLqDWy7to3WJU_ZMvSSaVKe2YDPJJFDOQnGIu9Su12CHRMLtrVRp7cT1PB-Pv9NOPdWf
references:
- https://cn-sec.com/archives/5047642.html
- https://vulnerability.circl.lu/vuln/fkie_cve-2023-5142
- https://www.cve.news/cve-2023-5142/amp/
- https://zone.ci/vulns/msec/307897.html
- https://zone.ci/secarticles/wx/502881.html
- https://zone.ci/aliyun/ali_nvd/19699.html
- https://zhiliao.h3c.com/questions/dispcont/295117
- https://www.cve.org/CVERecord?id=CVE-2023-5142
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/iot/H3C-%E4%BC%81%E4%B8%9A%E8%B7%AF%E7%94%B1%E5%99%A8%EF%BC%88ER%E3%80%81ERG2%E3%80%81GR%E7%B3%BB%E5%88%97%EF%BC%89%E4%BB%BB%E6%84%8F%E7%94%A8%E6%88%B7%E7%99%BB%E5%BD%95%E6%BC%8F%E6%B4%9E.md
- https://github.com/advisories/GHSA-cmhm-c9j2-c4m6
- https://vuldb.com/?id=240238
---

# H3C ER Series 路径遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/fSsivRbyFLqDWy7to3WJU_ZMvSSaVKe2YDPJJFDOQnGIu9Su12CHRMLtrVRp7cT1PB-Pv9NOPdWf) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：路径遍历
- **影响产品**：H3C ER Series
- **收录日期**：2023-09-26
- **PoC 状态**：Not yet public

## 描述

H3C ER Series是中国新华三（H3C）公司的一系列路由器。 H3C ER Series 存在路径遍历漏洞，该漏洞源于 /userLogin.asp 的部分代码可能导致路径遍历。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/5047642.html
- https://vulnerability.circl.lu/vuln/fkie_cve-2023-5142
- https://www.cve.news/cve-2023-5142/amp/
- https://zone.ci/vulns/msec/307897.html
- https://zone.ci/secarticles/wx/502881.html
- https://zone.ci/aliyun/ali_nvd/19699.html
- https://zhiliao.h3c.com/questions/dispcont/295117
- https://www.cve.org/CVERecord?id=CVE-2023-5142
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/iot/H3C-%E4%BC%81%E4%B8%9A%E8%B7%AF%E7%94%B1%E5%99%A8%EF%BC%88ER%E3%80%81ERG2%E3%80%81GR%E7%B3%BB%E5%88%97%EF%BC%89%E4%BB%BB%E6%84%8F%E7%94%A8%E6%88%B7%E7%99%BB%E5%BD%95%E6%BC%8F%E6%B4%9E.md
- https://github.com/advisories/GHSA-cmhm-c9j2-c4m6
- https://vuldb.com/?id=240238
