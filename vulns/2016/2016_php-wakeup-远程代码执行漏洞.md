---
title: PHP‘__wakeup()’远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: php
product: PHP
published: '2016-09-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/tid1ptvl8VSSDhfnVRzjHYH2OM22IB5l9_uONCLGoTcChtPDtvw8t6ylUvdSEsRo_htL5p5IlOFSsndp5plete4vaOSd2A
references:
- https://www.cnblogs.com/bmjoker/p/8889240.html
- https://blog.csdn.net/sun99/article/details/154003467
- https://rivers.chaitin.cn/blog/cqkbod90lnec5jjug4d0
- https://github.com/H3rmesk1t/Security-Learning/blob/main/PHPSec/PHP%E5%AE%89%E5%85%A8%E5%AD%A6%E4%B9%A0%E2%80%94%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E/PHP%E5%AE%89%E5%85%A8%E5%AD%A6%E4%B9%A0%E2%80%94%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/L0ading/p/12704096.html
- https://cryin.github.io/blog/PHP%20deserialization%20vulnerability%20analysis/
- https://cloud.tencent.com/developer/article/2118372
- https://blog.csdn.net/HBohan/article/details/121889044
- https://developer.aliyun.com/article/1220858
- https://web-sec.gitbook.io/wsa/advanced/deserialization/exploiting
- https://y4er.com/posts/unserialize/
- https://www.anquanke.com/post/id/84922
- https://www.ksyun.com/cms/notice/167.html
- https://www.wangsu.com/news/content/blog/3617
- https://blog.spoock.com/2016/11/03/php-wakeup/
- https://www.windylh.com/2017/04/09/php%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E%E5%88%A9%E7%94%A8/
- https://www.cnblogs.com/Pengj/p/17629254.html
- https://www.chabug.org/web/386.html
- https://lnng.top/posts/d8e5.html
- https://github.com/php/php-src/issues/9936
- https://vickieli.dev/insecure%20deserialization/magic-methods/
- https://notsosecure.com/remote-code-execution-php-unserialize
- https://medium.com/@mayank_prajapati/exploiting-php-insecure-deserialization-2e301557f12f
- https://www.dopethemes.com/understanding-php-deserialization-vulnerabilities-and-preventing-remote-code-execution/
---

# PHP‘__wakeup()’远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/tid1ptvl8VSSDhfnVRzjHYH2OM22IB5l9_uONCLGoTcChtPDtvw8t6ylUvdSEsRo_htL5p5IlOFSsndp5plete4vaOSd2A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：PHP
- **收录日期**：2016-09-12
- **PoC 状态**：Not yet public

## 描述

PHP（PHP：Hypertext Preprocessor，PHP：超文本预处理器）是PHP Group和开放源代码社区共同维护的一种开源的通用计算机脚本语言。该语言主要用于Web开发，支持多种数据库及操作系统。 PHP 5.6.25之前版本和7.0.10之前的7.x版本中的ext/standard/var_unserializer.c文件存在安全漏洞，该漏洞源于程序没有正确处理无效的对象。远程攻击者可借助特制的序列化数据利用该漏洞造成拒绝服务。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnblogs.com/bmjoker/p/8889240.html
- https://blog.csdn.net/sun99/article/details/154003467
- https://rivers.chaitin.cn/blog/cqkbod90lnec5jjug4d0
- https://github.com/H3rmesk1t/Security-Learning/blob/main/PHPSec/PHP%E5%AE%89%E5%85%A8%E5%AD%A6%E4%B9%A0%E2%80%94%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E/PHP%E5%AE%89%E5%85%A8%E5%AD%A6%E4%B9%A0%E2%80%94%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/L0ading/p/12704096.html
- https://cryin.github.io/blog/PHP%20deserialization%20vulnerability%20analysis/
- https://cloud.tencent.com/developer/article/2118372
- https://blog.csdn.net/HBohan/article/details/121889044
- https://developer.aliyun.com/article/1220858
- https://web-sec.gitbook.io/wsa/advanced/deserialization/exploiting
- https://y4er.com/posts/unserialize/
- https://www.anquanke.com/post/id/84922
- https://www.ksyun.com/cms/notice/167.html
- https://www.wangsu.com/news/content/blog/3617
- https://blog.spoock.com/2016/11/03/php-wakeup/
- https://www.windylh.com/2017/04/09/php%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E%E5%88%A9%E7%94%A8/
- https://www.cnblogs.com/Pengj/p/17629254.html
- https://www.chabug.org/web/386.html
- https://lnng.top/posts/d8e5.html
- https://github.com/php/php-src/issues/9936
- https://vickieli.dev/insecure%20deserialization/magic-methods/
- https://notsosecure.com/remote-code-execution-php-unserialize
- https://medium.com/@mayank_prajapati/exploiting-php-insecure-deserialization-2e301557f12f
- https://www.dopethemes.com/understanding-php-deserialization-vulnerabilities-and-preventing-remote-code-execution/
