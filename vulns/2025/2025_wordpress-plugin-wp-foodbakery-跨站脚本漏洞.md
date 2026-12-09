---
title: WordPress plugin WP Foodbakery 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: WordPress
published: '2025-02-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/4rg3ejyiRYwd90Xf-l0Zf8uAgx3Lj-q9q5TtQQ8TvvqkMuEZ28vpZ6jl9E-9PwhL0Ebu-g05zSH7XgAGCgAMWxj84DMnl_sEvqGrQQ
references:
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-49076
- https://cve.imfht.com/detail/CVE-2021-24389
- https://wpscan.com/vulnerability/23b8b8c4-cded-4887-a021-5f3ea610213b/
- https://www.rapid7.com/db/vulnerabilities/wp-foodbakery-plugin-cve-2021-24389/
- https://nvd.nist.gov/vuln/detail/CVE-2021-24389
- https://www.cve.org/CVERecord?id=CVE-2021-24389
- https://cvepremium.circl.lu/vuln/cve-2021-24389
- https://cve.imfht.com/detail/CVE-2021-24389?lang=en
- https://www.tenable.com/cve/CVE-2021-24389
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/cves/2021/CVE-2021-24389.yaml
---

# WordPress plugin WP Foodbakery 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4rg3ejyiRYwd90Xf-l0Zf8uAgx3Lj-q9q5TtQQ8TvvqkMuEZ28vpZ6jl9E-9PwhL0Ebu-g05zSH7XgAGCgAMWxj84DMnl_sEvqGrQQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：WordPress
- **收录日期**：2025-02-14
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin WP Foodbakery 4.7版本及之前版本存在跨站脚本漏洞，该漏洞源于包含一个反射型跨站脚本漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnvd.org.cn/flaw/show/CNVD-2021-49076
- https://cve.imfht.com/detail/CVE-2021-24389
- https://wpscan.com/vulnerability/23b8b8c4-cded-4887-a021-5f3ea610213b/
- https://www.rapid7.com/db/vulnerabilities/wp-foodbakery-plugin-cve-2021-24389/
- https://nvd.nist.gov/vuln/detail/CVE-2021-24389
- https://www.cve.org/CVERecord?id=CVE-2021-24389
- https://cvepremium.circl.lu/vuln/cve-2021-24389
- https://cve.imfht.com/detail/CVE-2021-24389?lang=en
- https://www.tenable.com/cve/CVE-2021-24389
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/cves/2021/CVE-2021-24389.yaml
