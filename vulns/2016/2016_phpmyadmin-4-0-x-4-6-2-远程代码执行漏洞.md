---
title: phpMyAdmin 4.0.x ～4.6.2 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: php
product: PHP
published: '2016-07-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/FHq42ooNREydmh-HHB7U61AwDkGTzAKgt06bbHWUFln8YIRPjyeyNM-P06wS6Yw_C8EdOWBIgO0lgHGjkazB-WUk3nQqPjx5lP7klOs
references:
- https://github.com/ADummmy/vulhub_Writeup/blob/main/PhpMyAdmin_RCE.md
- https://www.cnblogs.com/lthlsy/p/14773290.html
- https://blog.csdn.net/qq_41832837/article/details/110100845
- https://github.com/vulhub/vulhub/blob/master/phpmyadmin/CVE-2016-5734/README.zh-cn.md
- https://shawroot.hatenablog.com/entry/2020/01/08/phpMyAdmin_4.0.x%E2%80%944.6.2_%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%EF%BC%88CVE-2016-5734%EF%BC%89
- https://blog.csdn.net/haoxue__/article/details/129349436
- https://developer.aliyun.com/article/1099633
- https://www.exploit-db.com/exploits/40185
- https://nvd.nist.gov/vuln/detail/CVE-2016-5734
- https://github.com/vulhub/vulhub/blob/master/phpmyadmin/CVE-2016-5734/README.md
- https://www.phpmyadmin.net/security/PMASA-2016-27/
---

# phpMyAdmin 4.0.x ～4.6.2 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/FHq42ooNREydmh-HHB7U61AwDkGTzAKgt06bbHWUFln8YIRPjyeyNM-P06wS6Yw_C8EdOWBIgO0lgHGjkazB-WUk3nQqPjx5lP7klOs) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：PHP
- **收录日期**：2016-07-03
- **PoC 状态**：Not yet public

## 描述

phpMyAdmin是phpMyAdmin团队开发的一套免费的、基于Web的MySQL数据库管理工具。该工具能够创建和删除数据库，创建、删除、修改数据库表，执行SQL脚本命令等。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/ADummmy/vulhub_Writeup/blob/main/PhpMyAdmin_RCE.md
- https://www.cnblogs.com/lthlsy/p/14773290.html
- https://blog.csdn.net/qq_41832837/article/details/110100845
- https://github.com/vulhub/vulhub/blob/master/phpmyadmin/CVE-2016-5734/README.zh-cn.md
- https://shawroot.hatenablog.com/entry/2020/01/08/phpMyAdmin_4.0.x%E2%80%944.6.2_%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%EF%BC%88CVE-2016-5734%EF%BC%89
- https://blog.csdn.net/haoxue__/article/details/129349436
- https://developer.aliyun.com/article/1099633
- https://www.exploit-db.com/exploits/40185
- https://nvd.nist.gov/vuln/detail/CVE-2016-5734
- https://github.com/vulhub/vulhub/blob/master/phpmyadmin/CVE-2016-5734/README.md
- https://www.phpmyadmin.net/security/PMASA-2016-27/
