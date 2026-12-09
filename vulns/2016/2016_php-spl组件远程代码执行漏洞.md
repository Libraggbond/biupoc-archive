---
title: PHP SPL组件远程代码执行漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: php
product: PHP
published: '2016-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/MhGgfhwLXcMwXCRrWGXgFffO5vCxuLBKMfSWUt90jZ468JQ6Jfr0VnP-bo6TKeOn-PLM53bZd0DiKTEdNOGXYg
references:
- https://bbs.kanxue.com/thread-255213.htm
- https://cloud.tencent.com/developer/article/1526304
- https://www.tenablecloud.cn/plugins/nessus/77402
- https://blog.qualys.com/product-tech/2019/10/30/php-remote-code-execution-vulnerability-cve-2019-11043
- https://www.tenable.com/plugins/nessus/136744
- https://pentest-tools.com/vulnerabilities-exploits/php-7012-rce-dos-vulnerability-windows_5704
- https://www.evonide.com/breaking-phps-garbage-collection-and-unserialize/
- https://blog.calif.io/p/mad-bugs-finding-and-exploiting-a
- https://www.cnblogs.com/mrhonest/p/10892641.html
---

# PHP SPL组件远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/MhGgfhwLXcMwXCRrWGXgFffO5vCxuLBKMfSWUt90jZ468JQ6Jfr0VnP-bo6TKeOn-PLM53bZd0DiKTEdNOGXYg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：PHP
- **收录日期**：2016-01-19
- **PoC 状态**：Not yet public

## 描述

PHP（PHP：Hypertext Preprocessor，PHP：超文本预处理器）是PHP Group和开放源代码社区共同维护的一种开源的通用计算机脚本语言。SPL（Standard PHP Library，PHP标准库）是其中的一个用于解决典型问题（standard problems）的接口与类的集合组件。 PHP的SPL组件中存在释放后重用漏洞，该漏洞源于程序在执行反序列化时没有正确处理ArrayObject、SplObjectStorage和SplDoublyLinkedList类。远程攻击者可利用该漏洞执行任意代码。以下版本受到影响：PHP 5.4.44之前版本，5.5.28之前5.5.x版本，5.6.12之前5.6.x版本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://bbs.kanxue.com/thread-255213.htm
- https://cloud.tencent.com/developer/article/1526304
- https://www.tenablecloud.cn/plugins/nessus/77402
- https://blog.qualys.com/product-tech/2019/10/30/php-remote-code-execution-vulnerability-cve-2019-11043
- https://www.tenable.com/plugins/nessus/136744
- https://pentest-tools.com/vulnerabilities-exploits/php-7012-rce-dos-vulnerability-windows_5704
- https://www.evonide.com/breaking-phps-garbage-collection-and-unserialize/
- https://blog.calif.io/p/mad-bugs-finding-and-exploiting-a
- https://www.cnblogs.com/mrhonest/p/10892641.html
