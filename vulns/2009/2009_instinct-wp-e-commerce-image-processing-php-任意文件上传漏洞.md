---
title: Instinct WP e-Commerce 'image_processing.php'任意文件上传漏洞
cve: ''
severity: 中危
type: 其他
vendor: ''
product: Instinct WP e-Commerce
published: '2009-05-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/RJnXFhHoxi-44QTO8X_etM1jqXzKGHoyTK4DRt3sJeFJahfowN5j4M_9Bx_XIvfLafS3uOAfuyRCCl9Ynk0nk7QHfzArzeLZxTjeGfLmhO3zrs1ES1_0_GX2n-HGaLAQ
references:
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/wp-shopping-cart/instinct-wp-e-commerce-34-arbitrary-file-upload
- https://www.exploit-db.com/exploits/6867
- https://nvd.nist.gov/vuln/detail/CVE-2008-6811
- https://exchange.xforce.ibmcloud.com/vulnerabilities/46224
- https://www.invicti.com/web-application-vulnerabilities/wordpress-plugin-instinct-e-commerce-arbitrary-file-upload-3-4
- https://vulmon.com/vulnerabilitydetails?qid=CVE-2008-6811
- https://cve.imfht.com/detail/CVE-2008-6811?lang=en
---

# Instinct WP e-Commerce 'image_processing.php'任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/RJnXFhHoxi-44QTO8X_etM1jqXzKGHoyTK4DRt3sJeFJahfowN5j4M_9Bx_XIvfLafS3uOAfuyRCCl9Ynk0nk7QHfzArzeLZxTjeGfLmhO3zrs1ES1_0_GX2n-HGaLAQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：其他
- **影响产品**：Instinct WP e-Commerce
- **收录日期**：2009-05-18
- **PoC 状态**：Not yet public

## 描述

Wordpress e-Commerce Plugin 3.4版本及其早期版本的image_processing.php中存在无限制文件上传漏洞。远程攻击者可以借助上传一个具有可执行扩展名的文件并对wp-content/plugins/wp-shopping-cart/中的文件提交一个直接的请求来访问该文件，以执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/wp-shopping-cart/instinct-wp-e-commerce-34-arbitrary-file-upload
- https://www.exploit-db.com/exploits/6867
- https://nvd.nist.gov/vuln/detail/CVE-2008-6811
- https://exchange.xforce.ibmcloud.com/vulnerabilities/46224
- https://www.invicti.com/web-application-vulnerabilities/wordpress-plugin-instinct-e-commerce-arbitrary-file-upload-3-4
- https://vulmon.com/vulnerabilitydetails?qid=CVE-2008-6811
- https://cve.imfht.com/detail/CVE-2008-6811?lang=en
