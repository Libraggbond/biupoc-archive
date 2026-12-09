---
title: phpMyAdmin ‘filename_template’远程代码执行漏洞
cve: ''
severity: 中危
type: 远程代码执行
vendor: php
product: PHP
published: '2013-04-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/hDOLDAqHzHIi2jLNM9Ttw47FKJGYul9UxWE5sColBVtjfRsqOtqCd8j1blLKPtvb3r851JkJqDhBxAw6dXWJYgccXUDIAu5tlAhJ5nF-Tp3OVfOb_A
references:
- https://qkl.seebug.org/vuldb/ssvid-60768
- https://www.linuxidc.com/Linux/2013-04/83502.htm
- https://avd.aliyun.com/detail?id=AVD-2013-3239
- https://www.tenablecloud.cn/plugins/nessus/66295
- http://202.112.51.190:8080/vulns/1497?search_type=t_tag&keyword=remote
- https://qkl.seebug.org/appdir/phpMyAdmin
- https://nvd.nist.gov/vuln/detail/CVE-2013-3239
- https://github.com/advisories/GHSA-gg36-9346-9qx9
- https://bugzilla.redhat.com/show_bug.cgi?id=CVE-2013-3239
- https://www.invicti.com/web-application-vulnerabilities/phpmyadmin-improper-control-of-generation-of-code-code-injection-vulnerability-cve-2013-3239
---

# phpMyAdmin ‘filename_template’远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/hDOLDAqHzHIi2jLNM9Ttw47FKJGYul9UxWE5sColBVtjfRsqOtqCd8j1blLKPtvb3r851JkJqDhBxAw6dXWJYgccXUDIAu5tlAhJ5nF-Tp3OVfOb_A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：远程代码执行
- **影响产品**：PHP
- **收录日期**：2013-04-26
- **PoC 状态**：Not yet public

## 描述

phpMyAdmin是phpMyAdmin团队开发的一套免费的、基于Web的MySQL数据库管理工具。该工具能够创建和删除数据库，创建、删除、修改数据库表，执行SQL脚本命令等。 phpMyAdmin 3.5.8之前的3.5.x版本和4.0.0-rc3之前的4.x版本中存在漏洞。当配置SaveDir后，经过身份验证的远程攻击者可通过在导出文件后缀名后再加一后缀名，利用该漏洞执行任意代码，导致Apache HTTP服务器认为该文件可执行。例如：.php.sql的文件后缀名。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://qkl.seebug.org/vuldb/ssvid-60768
- https://www.linuxidc.com/Linux/2013-04/83502.htm
- https://avd.aliyun.com/detail?id=AVD-2013-3239
- https://www.tenablecloud.cn/plugins/nessus/66295
- http://202.112.51.190:8080/vulns/1497?search_type=t_tag&keyword=remote
- https://qkl.seebug.org/appdir/phpMyAdmin
- https://nvd.nist.gov/vuln/detail/CVE-2013-3239
- https://github.com/advisories/GHSA-gg36-9346-9qx9
- https://bugzilla.redhat.com/show_bug.cgi?id=CVE-2013-3239
- https://www.invicti.com/web-application-vulnerabilities/phpmyadmin-improper-control-of-generation-of-code-code-injection-vulnerability-cve-2013-3239
