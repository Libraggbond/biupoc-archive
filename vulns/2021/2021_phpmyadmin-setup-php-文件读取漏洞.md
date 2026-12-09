---
title: phpMyAdmin setup.php 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: php
product: PHP
published: '2021-03-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/oPjE1-ob_5YufqjsrPL_K1srIeXQj37Rwa-8mKGqfZKtOaun2BlVyzxh7-VIBR0iaDw5EvJkjeLjR47Yal8ALb3z
references:
- https://stack.chaitin.com/vuldb/detail/2ddd0dfd-9636-44e7-a066-00490e4ad918
---

# phpMyAdmin setup.php 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/oPjE1-ob_5YufqjsrPL_K1srIeXQj37Rwa-8mKGqfZKtOaun2BlVyzxh7-VIBR0iaDw5EvJkjeLjR47Yal8ALb3z) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：PHP
- **收录日期**：2021-03-11
- **PoC 状态**：Not yet public

## 描述

phpMyAdmin setup.php 文件读取漏洞是指 phpMyAdmin 2.8.0.3 版本在 `/scripts/setup.php` 文件中存在任意文件读取漏洞，攻击者可利用漏洞读取网站上的敏感文件。在受影响的 phpMyAdmin 版本中，`setup.php` 引入了 `Config.class.php`，并将用户传入的参数 `$configuration` 反序列化。引入的文件带有 `__wakeup` 魔术方法，魔术方法内部又调用了 `load` 函数解析并读取配置文件，因此可以构造序列化参数，造成反序列化漏洞。在一定条件下，恶意攻击者可以通过发送构造的 HTTP 请求在未经授权的情况下获取 phpMyAdmin 上的任意文件内容，导致服务器上的敏感信息遭到泄漏和进一步被利用，危害十分严重。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/2ddd0dfd-9636-44e7-a066-00490e4ad918
