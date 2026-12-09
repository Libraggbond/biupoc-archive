---
title: WordPress Ninja Tables Plugin /wp-admin/admin-ajax.php url 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: wordpress
product: WordPress Ninja Tables
published: '2025-08-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/xhk93xZpHRuBlDqamfTVu-oW6UFftYOGyuENWREepIkjdWz2aWSar2_wMMeql2G5kZhNRUsmH6sf0LDpulJMOqGfyjrbwwvz7vDvqatN-D9Cs4-nD3zbnLSeRQcfXNDetYvU
references:
- https://xbow.com/blog/xbow-ninja-tables
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/vulnerabilities/wordpress/wp-ninja-tables-lfi.yaml
- https://wpscan.com/plugin/ninja-tables/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/ninja-tables
- https://patchstack.com/database/wordpress/plugin/ninja-tables/vulnerabilities
---

# WordPress Ninja Tables Plugin /wp-admin/admin-ajax.php url 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xhk93xZpHRuBlDqamfTVu-oW6UFftYOGyuENWREepIkjdWz2aWSar2_wMMeql2G5kZhNRUsmH6sf0LDpulJMOqGfyjrbwwvz7vDvqatN-D9Cs4-nD3zbnLSeRQcfXNDetYvU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：WordPress Ninja Tables
- **收录日期**：2025-08-21
- **PoC 状态**：Not yet public

## 描述

该漏洞存在于 Wordpress Ninja Tables 插件中，攻击者可以通过发送特制的请求，利用插件的文件读取功能，读取服务器上的任意文件，可能导致敏感信息泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://xbow.com/blog/xbow-ninja-tables
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/vulnerabilities/wordpress/wp-ninja-tables-lfi.yaml
- https://wpscan.com/plugin/ninja-tables/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/ninja-tables
- https://patchstack.com/database/wordpress/plugin/ninja-tables/vulnerabilities
