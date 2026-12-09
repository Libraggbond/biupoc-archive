---
title: JimuReport /jmreport/dict/list 存在权限管理不当漏洞
cve: ''
severity: 严重
type: 越权访问
vendor: ''
product: JimuReport
published: '2024-09-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/dcwuZh1d7AZO_8P5AYl0FYlDjdG1XzSd1JvQD8nmDryNoV5rpHWghK1ArNi2MCtiOj8x7g_gYKyFN-UHqorhr5T-_Hc7XUjQeTIuUlAHwgBT--O7Dw
references:
- https://www.nsfocus.net/vulndb/105026
- https://www.hnitns.com/index.php?id=281
- https://www.wangsu.com/news/content/blog/3742
- https://github.com/jeecgboot/jimureport/issues/2904
- https://nvd.nist.gov/vuln/detail/CVE-2024-44893
- https://www.oscs1024.com/hd/MPS-lij4-9o80
- http://www.see-source.com/news/detail/2306.html
- https://cn-sec.com/archives/3178214.html
---

# JimuReport /jmreport/dict/list 存在权限管理不当漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/dcwuZh1d7AZO_8P5AYl0FYlDjdG1XzSd1JvQD8nmDryNoV5rpHWghK1ArNi2MCtiOj8x7g_gYKyFN-UHqorhr5T-_Hc7XUjQeTIuUlAHwgBT--O7Dw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：越权访问
- **影响产品**：JimuReport
- **收录日期**：2024-09-12
- **PoC 状态**：Not yet public

## 描述

JimuReport是中国JEECG开源的一个免费报表工具。JimuReport v1.7.8版本存在安全漏洞，该漏洞源于组件/jeecg-boot/jmreport/dict/list中存在问题，允许攻击者通过精心设计的GET请求提升权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.nsfocus.net/vulndb/105026
- https://www.hnitns.com/index.php?id=281
- https://www.wangsu.com/news/content/blog/3742
- https://github.com/jeecgboot/jimureport/issues/2904
- https://nvd.nist.gov/vuln/detail/CVE-2024-44893
- https://www.oscs1024.com/hd/MPS-lij4-9o80
- http://www.see-source.com/news/detail/2306.html
- https://cn-sec.com/archives/3178214.html
