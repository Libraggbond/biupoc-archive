---
title: Joomla Com_JCE 组件存在敏感信息泄露
cve: ''
severity: 高危
type: 敏感信息泄露
vendor: joomla
product: Joomla
published: '2023-03-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/_ogY-8-xQWafVuh4Wk7j96wSjEfzVeZ3HuDsr4HlYzsSVuwAalcoX_y-ryP62LXMsxnUsxiIt75yJxFoRG7P9rEDbuiMpdXY
references:
- https://www.hkcert.org/tc/security-bulletin/joomla-sensitive-information-disclosure-vulnerability
- https://www.hkcert.org/security-bulletin/joomla-sensitive-information-disclosure-vulnerability
- https://www.cert.org.cn/publish/main/upload/File/2018CNVD49.pdf
- https://nvd.nist.gov/vuln/detail/CVE-2015-7339
- https://www.sentinelone.com/vulnerability-database/cve-2023-40626/
- https://www.joomlacorner.com/joomla-news/joomla-vulnerability-news/688-joomla-jce-component-directory-traversal-vulnerability.html
- https://docs.joomla.org/images/cache/a/a2/Vulnerable_Extensions_List.html
---

# Joomla Com_JCE 组件存在敏感信息泄露

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_ogY-8-xQWafVuh4Wk7j96wSjEfzVeZ3HuDsr4HlYzsSVuwAalcoX_y-ryP62LXMsxnUsxiIt75yJxFoRG7P9rEDbuiMpdXY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：敏感信息泄露
- **影响产品**：Joomla
- **收录日期**：2023-03-14
- **PoC 状态**：Not yet public

## 描述

Joomla内容编辑器Com_JCE2.5.24版本数据库备份信息泄漏 攻击者在未授权的情况下，通过访问/sql/目录下的sql文件，即可看到网站所执行的sql语句，造成严重信息泄露，危害网站安全。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.hkcert.org/tc/security-bulletin/joomla-sensitive-information-disclosure-vulnerability
- https://www.hkcert.org/security-bulletin/joomla-sensitive-information-disclosure-vulnerability
- https://www.cert.org.cn/publish/main/upload/File/2018CNVD49.pdf
- https://nvd.nist.gov/vuln/detail/CVE-2015-7339
- https://www.sentinelone.com/vulnerability-database/cve-2023-40626/
- https://www.joomlacorner.com/joomla-news/joomla-vulnerability-news/688-joomla-jce-component-directory-traversal-vulnerability.html
- https://docs.joomla.org/images/cache/a/a2/Vulnerable_Extensions_List.html
