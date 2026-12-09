---
title: Page Manager任意文件上传漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: ''
product: Page Manager
published: '2009-09-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/yEP2TC43UZ6T1Z6WmhS65UYYtnJxoiKfz74fN3G5FMOKvIjxoWLT2QNYNjh9ygS9HJjv_dSVzsjNm_TPCQ
references:
- https://www.exploit-db.com/exploits/5936
- https://cxsecurity.com/cveshow/CVE-2008-7167
---

# Page Manager任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/yEP2TC43UZ6T1Z6WmhS65UYYtnJxoiKfz74fN3G5FMOKvIjxoWLT2QNYNjh9ygS9HJjv_dSVzsjNm_TPCQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：Page Manager
- **收录日期**：2009-09-08
- **PoC 状态**：Not yet public

## 描述

Page Manager是一个应用软件。访问和管理您的企业在 Facebook 主页和 Instagram 帐户中蓬勃发展所需的工具。 Page Manager 2006-02-04版本中的upload.php存在权限许可和访问控制漏洞。远程攻击者可以通过先上传一个带有可执行性扩展名的文件，按后再借助一个对未明目录中的文件的直接请求来访问它，从而实现任意代码执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.exploit-db.com/exploits/5936
- https://cxsecurity.com/cveshow/CVE-2008-7167
