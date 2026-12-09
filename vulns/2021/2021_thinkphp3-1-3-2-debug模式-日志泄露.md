---
title: Thinkphp3.1&3.2 debug模式-日志泄露
cve: ''
severity: 低危
type: 信息泄漏
vendor: php
product: PHP
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Wn9KuZCJOSFJ1jJvjMKAT308xvFHeUjd5raPGG4N14YEtuzoVDkiBIPgy8M2P3y4EEWkrrQiJc9NpFn29eaX5NiBGw
references:
- https://www.ddpoc.com/DVB-2021-1932.html
---

# Thinkphp3.1&3.2 debug模式-日志泄露

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Wn9KuZCJOSFJ1jJvjMKAT308xvFHeUjd5raPGG4N14YEtuzoVDkiBIPgy8M2P3y4EEWkrrQiJc9NpFn29eaX5NiBGw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：信息泄漏
- **影响产品**：PHP
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】ThinkPHP 【涉及版本】3.1，3.2 【漏洞描述】ThinkPHP在开启DEBUG的情况下会在Runtime目录下生成日志，而且debug很多网站没有关闭

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-1932.html
