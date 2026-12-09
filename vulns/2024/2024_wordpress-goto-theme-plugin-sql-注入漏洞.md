---
title: WordPress Goto Theme Plugin SQL 注入漏洞
cve: ''
severity: 高危
type: Injection
vendor: wordpress
product: WordPress
published: '2024-07-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/d96dZ6-48_rpv8V81gDK_Yi9zgsNPdpQAvfjYKKHl7justs6fkqZDQ9ptZv8kPQzhGTSLyP9Nh5otmSfsNkDAzvag6E_
references:
- https://cxsecurity.com/issue/WLB-2021050089
- https://jvndb.jvn.jp/ja/contents/2021/JVNDB-2021-007172.html
- https://wpscan.com/vulnerability/1cc6dc17-b019-49dd-8149-c8bba165eb30/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-themes/goto/goto-tour-travel-wordpress-theme-21-sql-injection
- https://seguridadwp.es/vulnerabilidades-wp/2021/04/goto-goto-tour-travel-wordpress-theme-2-1-sql-injection-cve-2021-24314-12947618
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-themes/goto
- https://cxsecurity.com/ascii/WLB-2021050089
---

# WordPress Goto Theme Plugin SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/d96dZ6-48_rpv8V81gDK_Yi9zgsNPdpQAvfjYKKHl7justs6fkqZDQ9ptZv8kPQzhGTSLyP9Nh5otmSfsNkDAzvag6E_) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Injection
- **影响产品**：WordPress
- **收录日期**：2024-07-12
- **PoC 状态**：Not yet public

## 描述

WordPress Goto Theme Plugin存在SQL注入漏洞。该漏洞是由于应用程序对HTTP请求中的参数 keywords 验证不足导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cxsecurity.com/issue/WLB-2021050089
- https://jvndb.jvn.jp/ja/contents/2021/JVNDB-2021-007172.html
- https://wpscan.com/vulnerability/1cc6dc17-b019-49dd-8149-c8bba165eb30/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-themes/goto/goto-tour-travel-wordpress-theme-21-sql-injection
- https://seguridadwp.es/vulnerabilidades-wp/2021/04/goto-goto-tour-travel-wordpress-theme-2-1-sql-injection-cve-2021-24314-12947618
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-themes/goto
- https://cxsecurity.com/ascii/WLB-2021050089
