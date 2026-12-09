---
title: W2B phpGreetCards 'index.php' 任意文件上传漏洞
cve: ''
severity: 中危
type: 远程代码执行
vendor: php
product: PHP
published: '2009-07-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Lrys_6dU6DAhRzJIAAQ3duBoSYYfbvfzOHSJhit0vYcKY-Ezk9CWMPGRSs_JmDacTH3VK4Qw6J9aif0YDv3TR05RG8gmk8QzH6AZ5BPv0g
references:
- https://cve.imfht.com/detail/CVE-2008-6849
- https://cxsecurity.com/cveshow/CVE-2008-6849/
- https://cxsecurity.com/cveproduct/15122/phpgreetcards/
- https://cve.imfht.com/detail/CVE-2008-6849?lang=en
---

# W2B phpGreetCards 'index.php' 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Lrys_6dU6DAhRzJIAAQ3duBoSYYfbvfzOHSJhit0vYcKY-Ezk9CWMPGRSs_JmDacTH3VK4Qw6J9aif0YDv3TR05RG8gmk8QzH6AZ5BPv0g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：远程代码执行
- **影响产品**：PHP
- **收录日期**：2009-07-08
- **PoC 状态**：Not yet public

## 描述

PhpGreetCards 3.7中的index.php存在未限制文件上传漏洞，允许远程攻击者通过先上传一个有可运行性的扩展名的文件，然后借助userfiles/number_shell.php列出的链接打开该文件，从而执行任意的PHP代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2008-6849
- https://cxsecurity.com/cveshow/CVE-2008-6849/
- https://cxsecurity.com/cveproduct/15122/phpgreetcards/
- https://cve.imfht.com/detail/CVE-2008-6849?lang=en
