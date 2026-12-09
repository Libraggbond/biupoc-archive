---
title: WordPress Lazy SEO插件lazyseo.php脚本任意文件上传漏洞
cve: ''
severity: 中危
type: 其他
vendor: wordpress
product: Lazy SEO
published: '2013-10-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/pKXiJWcy7gFPuJrUPkPCblU51hVWH6twmAKbh0F2u-sSTolTu9oF2lkzNp3SmXHIv56gtv9D-JzywVqMX4BC0S4Rh40-XY91lFSl_dcAE50V0l_HZZVjwHJM
references:
- https://nvd.nist.gov/vuln/detail/CVE-2013-5961
- https://wpscan.com/vulnerability/5fe2f5bd-e30b-4a59-8948-f441947c8d26/
- https://www.exploit-db.com/exploits/28452
- https://exchange.xforce.ibmcloud.com/vulnerabilities/87384
- https://www.cnblogs.com/security4399/p/3341820.html
- https://cve.imfht.com/detail/CVE-2013-5961
- https://www.zixuephp.com/wzht/webanquan/20150417_31078.html
- https://www.heiqu.com/c4256890166c8d702ca2b0f43c4aedbd.html
---

# WordPress Lazy SEO插件lazyseo.php脚本任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/pKXiJWcy7gFPuJrUPkPCblU51hVWH6twmAKbh0F2u-sSTolTu9oF2lkzNp3SmXHIv56gtv9D-JzywVqMX4BC0S4Rh40-XY91lFSl_dcAE50V0l_HZZVjwHJM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：其他
- **影响产品**：Lazy SEO
- **收录日期**：2013-10-01
- **PoC 状态**：Not yet public

## 描述

WordPress是WordPress软件基金会的一套使用PHP语言开发的博客平台，该平台支持在PHP和MySQL的服务器上架设个人博客网站。Lazy SEO是其中的一个搜索引擎优化插件。 WordPress平台下的Lazy SEO插件1.1.9版本中的lazyseo.php文件中存在无限制文件上传漏洞。远程攻击者可利用该漏洞通过上传PHP文件，随后发送直接请求位于wp-content/[year]/[month]/目录下的该文件进行访问，从而执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2013-5961
- https://wpscan.com/vulnerability/5fe2f5bd-e30b-4a59-8948-f441947c8d26/
- https://www.exploit-db.com/exploits/28452
- https://exchange.xforce.ibmcloud.com/vulnerabilities/87384
- https://www.cnblogs.com/security4399/p/3341820.html
- https://cve.imfht.com/detail/CVE-2013-5961
- https://www.zixuephp.com/wzht/webanquan/20150417_31078.html
- https://www.heiqu.com/c4256890166c8d702ca2b0f43c4aedbd.html
