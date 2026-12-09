---
title: ZZCMS 路径遍历漏洞
cve: ''
severity: 高危
type: 路径遍历
vendor: ''
product: ZCMS
published: '2024-08-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/8bWpKdtlQGQqdCHRBcwsikX-1z6DNUjiSqTpK7gqrEWJvQ1Vi_b8qaC8yGRy5EFQkA
references:
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-38194
- https://cve.imfht.com/detail/CVE-2024-7924
- https://www.dptech.com/index.php?m=content&c=index&a=show&catid=75&id=5406
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-36343
- https://stack.chaitin.com/poc/detail/4998
- https://www.sentinelone.com/vulnerability-database/cve-2024-7924/
- https://vuldb.com/vuln/275112
- https://nvd.nist.gov/vuln/detail/CVE-2024-7924
- https://cvefeed.io/vuln/detail/CVE-2024-7926
- https://github.com/advisories/GHSA-rvxx-h83g-7vgf
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/cves/2022/CVE-2022-40443.yaml
- https://github.com/advisories/GHSA-qj4j-qpxh-h623
---

# ZZCMS 路径遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8bWpKdtlQGQqdCHRBcwsikX-1z6DNUjiSqTpK7gqrEWJvQ1Vi_b8qaC8yGRy5EFQkA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：路径遍历
- **影响产品**：ZCMS
- **收录日期**：2024-08-21
- **PoC 状态**：Not yet public

## 描述

ZZCMS是中国ZZCMS团队的一套内容管理系统（CMS）。 ZZCMS 2023版本存在路径遍历漏洞，该漏洞源于文件/I/list.php的参数skin会导致路径遍历。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnvd.org.cn/flaw/show/CNVD-2024-38194
- https://cve.imfht.com/detail/CVE-2024-7924
- https://www.dptech.com/index.php?m=content&c=index&a=show&catid=75&id=5406
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-36343
- https://stack.chaitin.com/poc/detail/4998
- https://www.sentinelone.com/vulnerability-database/cve-2024-7924/
- https://vuldb.com/vuln/275112
- https://nvd.nist.gov/vuln/detail/CVE-2024-7924
- https://cvefeed.io/vuln/detail/CVE-2024-7926
- https://github.com/advisories/GHSA-rvxx-h83g-7vgf
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/cves/2022/CVE-2022-40443.yaml
- https://github.com/advisories/GHSA-qj4j-qpxh-h623
