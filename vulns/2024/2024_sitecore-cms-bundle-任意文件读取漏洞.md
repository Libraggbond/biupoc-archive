---
title: Sitecore CMS bundle 任意文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: sitecore
product: Sitecore
published: '2024-12-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/caF6wo93RM8MQyANz4W7GOLyNY_0B5bIVPpX8hRmC-pJiyQ0-aUdCjWFY1AomVIWFXXd71ThQKlffrRDcv4XHvYagGg6JZ8
references:
- https://www.assetnote.io/resources/research/leveraging-an-order-of-operations-bug-to-achieve-rce-in-sitecore-8-x---10-x/
- https://developer.cloud.tencent.com/article/2549724?policyId=1004
- https://qkl.seebug.org/vuldb/ssvid-99900
- https://cn-sec.com/archives/3545931.html
- https://www.tenable.com/plugins/was/114523
- https://blog.scrt.ch/2024/11/25/arbitrary-web-root-file-read-in-sitecore-before-v10-4-0-rev-010422/
- https://support.sitecore.com/kb?id=kb_article_view&sysparm_article=KB1003408
- https://www.acunetix.com/vulnerabilities/web/sitecore-arbitrary-file-read-cve-2024-46938/
---

# Sitecore CMS bundle 任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/caF6wo93RM8MQyANz4W7GOLyNY_0B5bIVPpX8hRmC-pJiyQ0-aUdCjWFY1AomVIWFXXd71ThQKlffrRDcv4XHvYagGg6JZ8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：Sitecore
- **收录日期**：2024-12-25
- **PoC 状态**：Not yet public

## 描述

文件读取漏洞是指攻击者通过某种方式获取对系统文件的读取权限，从而访问敏感信息，如配置文件、源代码、用户数据等。这种漏洞通常是由于应用程序未正确实施权限控制或者未对用户输入进行充分过滤和验证导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.assetnote.io/resources/research/leveraging-an-order-of-operations-bug-to-achieve-rce-in-sitecore-8-x---10-x/
- https://developer.cloud.tencent.com/article/2549724?policyId=1004
- https://qkl.seebug.org/vuldb/ssvid-99900
- https://cn-sec.com/archives/3545931.html
- https://www.tenable.com/plugins/was/114523
- https://blog.scrt.ch/2024/11/25/arbitrary-web-root-file-read-in-sitecore-before-v10-4-0-rev-010422/
- https://support.sitecore.com/kb?id=kb_article_view&sysparm_article=KB1003408
- https://www.acunetix.com/vulnerabilities/web/sitecore-arbitrary-file-read-cve-2024-46938/
