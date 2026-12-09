---
title: Tomcat 管理端点默认凭据漏洞
cve: ''
severity: 高危
type: Other
vendor: apache
product: Tomcat
published: '2024-07-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/duliA_4Bi9aLF9cUF81rhKjuPDD-9xs46jWZjf8pLBxLrgReTlqTKMTvT6ODHQS6VYDLEcsK9BHo9PGX9ElRhQ
references:
- https://www.dell.com/support/kbdoc/zh-cn/000206114/idpa-apache-tomcat-%E9%BB%98%E8%AE%A4%E5%AE%89%E8%A3%85%E7%9A%84%E5%AE%89%E5%85%A8%E6%BC%8F%E6%B4%9E
- https://f002.backblazeb2.com/file/sec-news-backup/files/writeup/blog.heysec.org/_archives_980/index.html
- https://wh0ale.github.io/2018/12/23/2018-12-23-%E5%88%A9%E7%94%A8Tomcat%20Manager%E7%9A%84%E5%A4%9A%E7%A7%8D%E6%96%B9%E6%B3%95/
- https://www.anquanke.com/post/id/223002
- https://www.fortiguard.com/cn/outbreak-alert/apache-tomcat-rce
- https://zhuanlan.zhihu.com/p/655558858
- https://www.hkcert.org/tc/security-bulletin/apache-tomcat-remote-code-execution-vulnerability_20250312
- https://www.cnblogs.com/Junglezt/p/18122284
- https://www.ujcms.com/articles/63304506924591617.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/middleware/Tomcat8-%E5%BC%B1%E5%8F%A3%E4%BB%A4+%E5%90%8E%E5%8F%B0getshell%E6%BC%8F%E6%B4%9E.md
- https://onsecurity.io/article/pentest-files-tomcat-rce-2/
- https://forum.greenbone.net/t/tomcat-admin-default-credentials-script-is-not-working-anymore/9371
- https://www.cobalt.io/vulnerability-wiki/inf1/network-weak-default-credentials-for-tomcat
- https://www.linkedin.com/posts/redteamworld_apache-tomcat-default-manager-credentials-activity-7419664797773934593-MGPA
- https://www.acunetix.com/vulnerabilities/web/apache-tomcat-insecure-default-administrative-password/
- https://medium.com/@24bkdoor/is-this-tomcat-a-weakling-apache-3c9ac6ef0b54
- https://tomcat.apache.org/security-10.html
- https://nvd.nist.gov/vuln/detail/cve-2026-29145
- https://www.upwind.io/feed/apache-tomcat-vulnerability-cve-2025-24813-exposes-servers-to-rce-risks
- https://www.zscaler.com/blogs/security-research/cve-2025-24813-apache-tomcat-vulnerable-rce-attacks
---

# Tomcat 管理端点默认凭据漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/duliA_4Bi9aLF9cUF81rhKjuPDD-9xs46jWZjf8pLBxLrgReTlqTKMTvT6ODHQS6VYDLEcsK9BHo9PGX9ElRhQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Other
- **影响产品**：Tomcat
- **收录日期**：2024-07-18
- **PoC 状态**：Not yet public

## 描述

此签名检测的是使用默认凭据登录tomcat管理页面。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.dell.com/support/kbdoc/zh-cn/000206114/idpa-apache-tomcat-%E9%BB%98%E8%AE%A4%E5%AE%89%E8%A3%85%E7%9A%84%E5%AE%89%E5%85%A8%E6%BC%8F%E6%B4%9E
- https://f002.backblazeb2.com/file/sec-news-backup/files/writeup/blog.heysec.org/_archives_980/index.html
- https://wh0ale.github.io/2018/12/23/2018-12-23-%E5%88%A9%E7%94%A8Tomcat%20Manager%E7%9A%84%E5%A4%9A%E7%A7%8D%E6%96%B9%E6%B3%95/
- https://www.anquanke.com/post/id/223002
- https://www.fortiguard.com/cn/outbreak-alert/apache-tomcat-rce
- https://zhuanlan.zhihu.com/p/655558858
- https://www.hkcert.org/tc/security-bulletin/apache-tomcat-remote-code-execution-vulnerability_20250312
- https://www.cnblogs.com/Junglezt/p/18122284
- https://www.ujcms.com/articles/63304506924591617.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/middleware/Tomcat8-%E5%BC%B1%E5%8F%A3%E4%BB%A4+%E5%90%8E%E5%8F%B0getshell%E6%BC%8F%E6%B4%9E.md
- https://onsecurity.io/article/pentest-files-tomcat-rce-2/
- https://forum.greenbone.net/t/tomcat-admin-default-credentials-script-is-not-working-anymore/9371
- https://www.cobalt.io/vulnerability-wiki/inf1/network-weak-default-credentials-for-tomcat
- https://www.linkedin.com/posts/redteamworld_apache-tomcat-default-manager-credentials-activity-7419664797773934593-MGPA
- https://www.acunetix.com/vulnerabilities/web/apache-tomcat-insecure-default-administrative-password/
- https://medium.com/@24bkdoor/is-this-tomcat-a-weakling-apache-3c9ac6ef0b54
- https://tomcat.apache.org/security-10.html
- https://nvd.nist.gov/vuln/detail/cve-2026-29145
- https://www.upwind.io/feed/apache-tomcat-vulnerability-cve-2025-24813-exposes-servers-to-rce-risks
- https://www.zscaler.com/blogs/security-research/cve-2025-24813-apache-tomcat-vulnerable-rce-attacks
