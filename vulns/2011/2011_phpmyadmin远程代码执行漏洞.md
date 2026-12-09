---
title: phpMyAdmin远程代码执行漏洞
cve: ''
severity: 中危
type: XSS
vendor: php
product: PHP
published: '2011-08-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/03yic-7uXtnV_yRdWQ5myrBwk1c0x5Pwl-qtQmwEwTOCAKL1Wvi7NLuac4XKqwJRSiDUkCMj8_Int6uZKw
references:
- https://github.com/ADummmy/vulhub_Writeup/blob/main/PhpMyAdmin_RCE.md
- https://blog.csdn.net/qq_20737293/article/details/123992618
- https://developer.aliyun.com/article/1099633
- https://stack.chaitin.com/vuldb/detail/cc071981-c97d-4a23-beff-f2aac7085720
- https://www.cnblogs.com/lthlsy/p/14773290.html
- https://zgao.top/cve-2018-19968-phpmyadmin%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E5%8C%85%E5%90%AB-%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0/
- https://cloud.tencent.com/developer/article/2148894
- https://github.com/vulhub/vulhub/blob/master/phpmyadmin/CVE-2016-5734/README.zh-cn.md
- https://medium.com/@souleimangeudi/phpmyadmin-4-8-0-4-8-1-authenticated-remote-code-execution-cve-2018-12613-239688d710e4
- https://www.exploit-db.com/exploits/50457
- https://nvd.nist.gov/vuln/detail/CVE-2018-12613
- https://nvd.nist.gov/vuln/detail/CVE-2016-5734
---

# phpMyAdmin远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/03yic-7uXtnV_yRdWQ5myrBwk1c0x5Pwl-qtQmwEwTOCAKL1Wvi7NLuac4XKqwJRSiDUkCMj8_Int6uZKw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：PHP
- **收录日期**：2011-08-02
- **PoC 状态**：Not yet public

## 描述

phpMyAdmin是用PHP编写的工具，用于通过WEB管理MySQL。 由于发送给表格打印预览脚本中表格名称的某些输入在返回给用户之前，没有正确过滤，从而导致跨站脚本攻击。远程攻击者可利用此漏洞执行任意HTML和脚本代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/ADummmy/vulhub_Writeup/blob/main/PhpMyAdmin_RCE.md
- https://blog.csdn.net/qq_20737293/article/details/123992618
- https://developer.aliyun.com/article/1099633
- https://stack.chaitin.com/vuldb/detail/cc071981-c97d-4a23-beff-f2aac7085720
- https://www.cnblogs.com/lthlsy/p/14773290.html
- https://zgao.top/cve-2018-19968-phpmyadmin%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E5%8C%85%E5%90%AB-%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0/
- https://cloud.tencent.com/developer/article/2148894
- https://github.com/vulhub/vulhub/blob/master/phpmyadmin/CVE-2016-5734/README.zh-cn.md
- https://medium.com/@souleimangeudi/phpmyadmin-4-8-0-4-8-1-authenticated-remote-code-execution-cve-2018-12613-239688d710e4
- https://www.exploit-db.com/exploits/50457
- https://nvd.nist.gov/vuln/detail/CVE-2018-12613
- https://nvd.nist.gov/vuln/detail/CVE-2016-5734
