---
title: WordPress plugin Optio Dentistry 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: WordPress
published: '2024-12-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/LsOSSHEwxfAnOLiH9JFOtMaDzLly8KP82NQ6K_T3tRTjWjAi8oGil1pmxVUV_dDDTx59l4vgylznpN3FbsBCTU3HfQXi9MV8bAzQm2fi
references:
- https://hossted.com/knowledge-base/newsflash/business-and-enterprise-solutions/cms/wordpress-stored-cross-site-scripting-via-optio-lightbox-shortcode-in-optio-dentistry-plugin/
- https://www.vulmon.com/vulnerabilitydetails?qid=CVE-2024-12507&sortby=bydate
- https://solidwp.com/blog/wordpress-vulnerability-report-september-10-2025/
- https://ogma.in/understanding-and-mitigating-cve-2024-12507-optio-dentistry-stored-cross-site-scripting-vulnerability
- https://www.cisa.gov/news-events/bulletins/sb24-365
- https://www.wordfence.com/threat-intel/vulnerabilities/researchers/yudha?sortby=date&sort=asc&page=1
- https://wordpress.org/plugins/optio-dentistry/
- https://nvd.nist.gov/vuln/detail/CVE-2025-9853
- https://access.redhat.com/security/cve/cve-2025-9853
- https://www.cve.org/CVERecord?id=CVE-2024-12507
- https://github.com/advisories/GHSA-g868-m2cr-36rw
- https://app.opencve.io/cve/CVE-2024-12507
---

# WordPress plugin Optio Dentistry 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/LsOSSHEwxfAnOLiH9JFOtMaDzLly8KP82NQ6K_T3tRTjWjAi8oGil1pmxVUV_dDDTx59l4vgylznpN3FbsBCTU3HfQXi9MV8bAzQm2fi) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：WordPress
- **收录日期**：2024-12-26
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Optio Dentistry 2.1版本及之前版本存在跨站脚本漏洞，该漏洞源于插件的optio-lightbox函数包含一个存储型跨站脚本漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://hossted.com/knowledge-base/newsflash/business-and-enterprise-solutions/cms/wordpress-stored-cross-site-scripting-via-optio-lightbox-shortcode-in-optio-dentistry-plugin/
- https://www.vulmon.com/vulnerabilitydetails?qid=CVE-2024-12507&sortby=bydate
- https://solidwp.com/blog/wordpress-vulnerability-report-september-10-2025/
- https://ogma.in/understanding-and-mitigating-cve-2024-12507-optio-dentistry-stored-cross-site-scripting-vulnerability
- https://www.cisa.gov/news-events/bulletins/sb24-365
- https://www.wordfence.com/threat-intel/vulnerabilities/researchers/yudha?sortby=date&sort=asc&page=1
- https://wordpress.org/plugins/optio-dentistry/
- https://nvd.nist.gov/vuln/detail/CVE-2025-9853
- https://access.redhat.com/security/cve/cve-2025-9853
- https://www.cve.org/CVERecord?id=CVE-2024-12507
- https://github.com/advisories/GHSA-g868-m2cr-36rw
- https://app.opencve.io/cve/CVE-2024-12507
