---
title: PHP FPM fpm_main.c 远程代码执行漏洞
cve: ''
severity: 高危
type: Code-execution
vendor: php
product: PHP
published: '2024-08-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/FJqO6uCwKqaSNs8stBFJRt0t_RSaPCXv2IRt0MvdyIL7gBDwSSEeRDZsl6JexSX7PH0zxBlDqE2_IO_-obmrTF8VJmto7Q
references:
- https://www.mycert.org.my/portal/advisory?id=MA-756.102019
- https://www.anquanke.com/post/id/189415
- https://blog.orange.tw/posts/2019-10-an-analysis-and-thought-about-recently/
- https://www.secpod.com/blog/php-rce-exploited-in-the-wild-cve-2019-11043
- https://cloud.tencent.com/developer/article/1536640
- https://hackerone.com/reports/722327
- https://www.tenablecloud.cn/plugins/nessus/136744
- https://www.svenbeast.com/post/dyp738nRt/
- https://bugs.php.net/78599
- https://nsfocusglobal.com/php-fpm-remote-code-execution-vulnerability-cve-2019-11043-threat-alert/
- https://www.dptech.com/index.php?m=content&c=index&a=show&catid=1695&id=1845
- https://developer.jdcloud.com/article/767
- https://www.tenable.com/blog/cve-2019-11043-vulnerability-in-php-fpm-could-lead-to-remote-code-execution-on-nginx
- https://www.nsfocus.com.cn/html/2019/39_1025/829.html
- https://blog.detectify.com/product-updates/cve-2019-11043-nginx-php-fpm-exploit/
- https://nvd.nist.gov/vuln/detail/CVE-2019-11043
- https://bugs.php.net/bug.php?id=78599
---

# PHP FPM fpm_main.c 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/FJqO6uCwKqaSNs8stBFJRt0t_RSaPCXv2IRt0MvdyIL7gBDwSSEeRDZsl6JexSX7PH0zxBlDqE2_IO_-obmrTF8VJmto7Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Code-execution
- **影响产品**：PHP
- **收录日期**：2024-08-07
- **PoC 状态**：Not yet public

## 描述

PHP FPM存在远程代码执行漏洞。该漏洞是由于fpm_main.c对用户输入的数据验证不足导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.mycert.org.my/portal/advisory?id=MA-756.102019
- https://www.anquanke.com/post/id/189415
- https://blog.orange.tw/posts/2019-10-an-analysis-and-thought-about-recently/
- https://www.secpod.com/blog/php-rce-exploited-in-the-wild-cve-2019-11043
- https://cloud.tencent.com/developer/article/1536640
- https://hackerone.com/reports/722327
- https://www.tenablecloud.cn/plugins/nessus/136744
- https://www.svenbeast.com/post/dyp738nRt/
- https://bugs.php.net/78599
- https://nsfocusglobal.com/php-fpm-remote-code-execution-vulnerability-cve-2019-11043-threat-alert/
- https://www.dptech.com/index.php?m=content&c=index&a=show&catid=1695&id=1845
- https://developer.jdcloud.com/article/767
- https://www.tenable.com/blog/cve-2019-11043-vulnerability-in-php-fpm-could-lead-to-remote-code-execution-on-nginx
- https://www.nsfocus.com.cn/html/2019/39_1025/829.html
- https://blog.detectify.com/product-updates/cve-2019-11043-nginx-php-fpm-exploit/
- https://nvd.nist.gov/vuln/detail/CVE-2019-11043
- https://bugs.php.net/bug.php?id=78599
