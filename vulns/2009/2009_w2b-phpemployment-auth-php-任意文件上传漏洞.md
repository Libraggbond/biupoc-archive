---
title: W2B phpEmployment 'auth.php'任意文件上传漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: php
product: PHP
published: '2009-08-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/P6erC79lCz6qHNa4i-IWrH8QBgJjAdHvRhHoHnwL6JoBV_HOSg_RsrJAM8o0z6mC8pRr48LHMPurfmx4GRbIg34kC_-7AxNkGmN2M1g
references:
- https://nvd.nist.gov/vuln/detail/CVE-2008-6920
- https://cve.imfht.com/detail/CVE-2008-6920?lang=en
- https://cve.imfht.com/detail/CVE-2008-6920
- https://cxsecurity.com/cveproduct/3583/15150/phpemployment/
- https://cxsecurity.com/issue/WLB-2009080092
- https://www.wafai.cn/vulnerabilities/CVE-2008-6920
---

# W2B phpEmployment 'auth.php'任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/P6erC79lCz6qHNa4i-IWrH8QBgJjAdHvRhHoHnwL6JoBV_HOSg_RsrJAM8o0z6mC8pRr48LHMPurfmx4GRbIg34kC_-7AxNkGmN2M1g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：PHP
- **收录日期**：2009-08-11
- **PoC 状态**：Not yet public

## 描述

phpEmployment 1.8的auth.php中存在无限制文件上传漏洞。远程攻击者通过在regnew操作时上传一个具有可执行扩展名的文件并通过对photoes/的文件的一个直接请求来访问该文件，以执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2008-6920
- https://cve.imfht.com/detail/CVE-2008-6920?lang=en
- https://cve.imfht.com/detail/CVE-2008-6920
- https://cxsecurity.com/cveproduct/3583/15150/phpemployment/
- https://cxsecurity.com/issue/WLB-2009080092
- https://www.wafai.cn/vulnerabilities/CVE-2008-6920
