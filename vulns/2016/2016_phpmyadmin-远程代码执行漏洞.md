---
title: phpMyAdmin 远程代码执行漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: php
product: PHP
published: '2016-12-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/5oddnzO5Td7ckcxPWR7VdoK5DomqIDEkYGqp6t6geLxfc6242p22a-RcxORasXg6R5oG7d6DXx6jOYf64KU
references:
- https://github.com/ADummmy/vulhub_Writeup/blob/main/PhpMyAdmin_RCE.md
- https://blog.csdn.net/qq_20737293/article/details/123992618
- https://www.cnblogs.com/lthlsy/p/14773290.html
- https://stack.chaitin.com/vuldb/detail/cc071981-c97d-4a23-beff-f2aac7085720
- https://cloud.tencent.com/developer/article/2148894
- https://zgao.top/cve-2018-19968-phpmyadmin%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E5%8C%85%E5%90%AB-%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0/
- https://medium.com/@souleimangeudi/phpmyadmin-4-8-0-4-8-1-authenticated-remote-code-execution-cve-2018-12613-239688d710e4
- https://github.com/vulhub/vulhub/blob/master/phpmyadmin/CVE-2018-12613/README.zh-cn.md
- https://developer.aliyun.com/article/679633
- https://www.exploit-db.com/exploits/50457
- https://lcx.cc/post/1561/
- https://blog.csdn.net/qq_41832837/article/details/110100845
- https://github.com/vulhub/vulhub/blob/master/phpmyadmin/CVE-2016-5734/README.zh-cn.md
- https://nvd.nist.gov/vuln/detail/cve-2018-12613
- https://www.phpmyadmin.net/security/PMASA-2018-4/
---

# phpMyAdmin 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5oddnzO5Td7ckcxPWR7VdoK5DomqIDEkYGqp6t6geLxfc6242p22a-RcxORasXg6R5oG7d6DXx6jOYf64KU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：PHP
- **收录日期**：2016-12-11
- **PoC 状态**：Not yet public

## 描述

phpMyAdmin中存在代码注入漏洞。攻击者可利用该漏洞执行远程代码攻击。以下版本受到影响：phpMyAdmin 4.6.4之前的4.6.x版本，4.4.15.8之前的4.4.x版本，4.0.10.17之前的4.0.x版本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/ADummmy/vulhub_Writeup/blob/main/PhpMyAdmin_RCE.md
- https://blog.csdn.net/qq_20737293/article/details/123992618
- https://www.cnblogs.com/lthlsy/p/14773290.html
- https://stack.chaitin.com/vuldb/detail/cc071981-c97d-4a23-beff-f2aac7085720
- https://cloud.tencent.com/developer/article/2148894
- https://zgao.top/cve-2018-19968-phpmyadmin%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E5%8C%85%E5%90%AB-%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0/
- https://medium.com/@souleimangeudi/phpmyadmin-4-8-0-4-8-1-authenticated-remote-code-execution-cve-2018-12613-239688d710e4
- https://github.com/vulhub/vulhub/blob/master/phpmyadmin/CVE-2018-12613/README.zh-cn.md
- https://developer.aliyun.com/article/679633
- https://www.exploit-db.com/exploits/50457
- https://lcx.cc/post/1561/
- https://blog.csdn.net/qq_41832837/article/details/110100845
- https://github.com/vulhub/vulhub/blob/master/phpmyadmin/CVE-2016-5734/README.zh-cn.md
- https://nvd.nist.gov/vuln/detail/cve-2018-12613
- https://www.phpmyadmin.net/security/PMASA-2018-4/
