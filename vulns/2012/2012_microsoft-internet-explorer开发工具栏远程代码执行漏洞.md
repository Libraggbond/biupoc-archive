---
title: Microsoft Internet Explorer开发工具栏远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: microsoft
product: Microsoft Internet Explorer
published: '2012-06-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Mmn1knHBP3TQO4ccjFfLTdImiKKS7g9w-SG81ynMsJ4sPy9PX-UFLk5PBDiCDYleVPQU2g_bf0sakAtSC_p-eDQuN0DPFQeLTvMJoKoYquYaBElsJ9QvchSI6iFN
references:
- https://zone.ci/aliyun/ali_nvd/208913.html
- https://nvd.nist.gov/vuln/detail/CVE-2012-1874
- https://cve.imfht.com/detail/CVE-2012-1874?lang=en
- https://avd.aliyun.com/product?prod=ie
---

# Microsoft Internet Explorer开发工具栏远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Mmn1knHBP3TQO4ccjFfLTdImiKKS7g9w-SG81ynMsJ4sPy9PX-UFLk5PBDiCDYleVPQU2g_bf0sakAtSC_p-eDQuN0DPFQeLTvMJoKoYquYaBElsJ9QvchSI6iFN) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Microsoft Internet Explorer
- **收录日期**：2012-06-13
- **PoC 状态**：Not yet public

## 描述

Microsoft Internet Explorer是美国微软（Microsoft）公司发布的Windows操作系统中默认捆绑的Web浏览器。 Microsoft Internet Explorer 8至9版本中存在漏洞，该漏洞源于未正确处理内存中的对象。远程攻击者可利用该漏洞通过访问一个已删除的对象执行任意代码。也称“开发工具栏远程代码执行漏洞”。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://zone.ci/aliyun/ali_nvd/208913.html
- https://nvd.nist.gov/vuln/detail/CVE-2012-1874
- https://cve.imfht.com/detail/CVE-2012-1874?lang=en
- https://avd.aliyun.com/product?prod=ie
