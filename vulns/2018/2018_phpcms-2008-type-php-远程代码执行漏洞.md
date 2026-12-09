---
title: PHPCMS 2008 type.php 远程代码执行漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: php
product: PHP
published: '2018-11-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/X3UvcSTp21eGbm74Sd9WEA-KtCLzbV5EUauBm9BDu-m6XLjrMQqoAlHCllKhPyEi3LdviTHLBo1qoQXdMCMzU3jTwdlyPT9T
references:
- https://www.cnblogs.com/ichunqiu/p/10039579.html
- https://cws6.github.io/2019/03/24/phpcms2008%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E/
- https://blog.csdn.net/weixin_43263451/article/details/123664523
- https://scanv.yunaq.com/news/5bfe801c678e00732a440db1.html
- https://developer.aliyun.com/article/673603
- https://www.jianshu.com/p/6aa5e8520ee4
- http://chybeta.github.io/2018/11/29/phpcms-2008-type-php-%E5%89%8D%E5%8F%B0%E4%BB%A3%E7%A0%81%E6%B3%A8%E5%85%A5getshell%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90/
- https://nvd.nist.gov/vuln/detail/CVE-2018-19127
- https://www.alibabacloud.com/blog/new-vulnerability-found-in-the-decade-old-phpcms-2008-can-lead-to-fresh-webshell-attacks_594275
- https://github.com/advisories/GHSA-p498-q357-m3p7
---

# PHPCMS 2008 type.php 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/X3UvcSTp21eGbm74Sd9WEA-KtCLzbV5EUauBm9BDu-m6XLjrMQqoAlHCllKhPyEi3LdviTHLBo1qoQXdMCMzU3jTwdlyPT9T) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：PHP
- **收录日期**：2018-11-09
- **PoC 状态**：Not yet public

## 描述

PHPCMS是一套基于PHP和Mysql架构的网站内容管理系统。该系统包括新闻、图片、下载、信息、产品等模块。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnblogs.com/ichunqiu/p/10039579.html
- https://cws6.github.io/2019/03/24/phpcms2008%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E/
- https://blog.csdn.net/weixin_43263451/article/details/123664523
- https://scanv.yunaq.com/news/5bfe801c678e00732a440db1.html
- https://developer.aliyun.com/article/673603
- https://www.jianshu.com/p/6aa5e8520ee4
- http://chybeta.github.io/2018/11/29/phpcms-2008-type-php-%E5%89%8D%E5%8F%B0%E4%BB%A3%E7%A0%81%E6%B3%A8%E5%85%A5getshell%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90/
- https://nvd.nist.gov/vuln/detail/CVE-2018-19127
- https://www.alibabacloud.com/blog/new-vulnerability-found-in-the-decade-old-phpcms-2008-can-lead-to-fresh-webshell-attacks_594275
- https://github.com/advisories/GHSA-p498-q357-m3p7
