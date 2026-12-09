---
title: OurPhp ourphp_langview.php SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: php
product: PHP
published: '2024-12-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/1u4PaaJybLac5TKeQ5lziio_xvh1Qdyirx-YG4zxG8BsjA2c3zHsdi6QXvrtttAjUQ-KAn7mQdIpsEvY8GRSZQCU
references:
- https://www.secevery.com/toBugInfo?id=1869222275507339265
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-34777
- https://sp4zcmd.github.io/2021/08/29/%E4%BB%A3%E7%A0%81%E5%AE%A1%E8%AE%A1%EF%BC%9AOurphp%E5%90%8E%E5%8F%B0SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E/
- https://www.cnblogs.com/depycode/p/7338605.html
- https://wooyun.laolisafe.com/bug_detail.php?wybug_id=wooyun-2015-0108359
- https://zone.ci/aliyun/ali_nonvd/247464.html
- https://vuldb.com/vuln/227498
- https://cve.imfht.com/poc_detail/db246892ebeb877e9b2f6ab0ca0e71908581e8e3
---

# OurPhp ourphp_langview.php SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1u4PaaJybLac5TKeQ5lziio_xvh1Qdyirx-YG4zxG8BsjA2c3zHsdi6QXvrtttAjUQ-KAn7mQdIpsEvY8GRSZQCU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：PHP
- **收录日期**：2024-12-18
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secevery.com/toBugInfo?id=1869222275507339265
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-34777
- https://sp4zcmd.github.io/2021/08/29/%E4%BB%A3%E7%A0%81%E5%AE%A1%E8%AE%A1%EF%BC%9AOurphp%E5%90%8E%E5%8F%B0SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E/
- https://www.cnblogs.com/depycode/p/7338605.html
- https://wooyun.laolisafe.com/bug_detail.php?wybug_id=wooyun-2015-0108359
- https://zone.ci/aliyun/ali_nonvd/247464.html
- https://vuldb.com/vuln/227498
- https://cve.imfht.com/poc_detail/db246892ebeb877e9b2f6ab0ca0e71908581e8e3
