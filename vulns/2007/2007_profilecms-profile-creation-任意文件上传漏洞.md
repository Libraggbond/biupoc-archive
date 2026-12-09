---
title: ProfileCMS Profile Creation 任意文件上传漏洞
cve: ''
severity: 中危
type: 远程代码执行
vendor: ''
product: ProfileCMS
published: '2007-10-31'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/a6w4sFCAAq9BaZJYaeE4wmRL-UgrLTMSNTryCK6MkUJtJnNxtQhUsS7kbmgo_ix5IZ_OzJ9ZhLjC9RsEiG_xDlmU3aZ8UkNz8FY
references:
- https://nvd.nist.gov/vuln/detail/CVE-2007-5720
- https://www.exploit-db.com/exploits/4586
- https://cve.imfht.com/detail/CVE-2007-5720
- https://www.cvedetails.com/cve/CVE-2007-5720/
- https://exchange.xforce.ibmcloud.com/vulnerabilities/38185
- https://cve.imfht.com/detail/CVE-2007-5720?lang=en
---

# ProfileCMS Profile Creation 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/a6w4sFCAAq9BaZJYaeE4wmRL-UgrLTMSNTryCK6MkUJtJnNxtQhUsS7kbmgo_ix5IZ_OzJ9ZhLjC9RsEiG_xDlmU3aZ8UkNz8FY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：远程代码执行
- **影响产品**：ProfileCMS
- **收录日期**：2007-10-31
- **PoC 状态**：Not yet public

## 描述

ProfileCMS 的资料脚本中存在不限制文件上传漏洞。远程攻击者可以借助未明向量，且涉及一个资料的创建，以上传并执行任意PHP指令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2007-5720
- https://www.exploit-db.com/exploits/4586
- https://cve.imfht.com/detail/CVE-2007-5720
- https://www.cvedetails.com/cve/CVE-2007-5720/
- https://exchange.xforce.ibmcloud.com/vulnerabilities/38185
- https://cve.imfht.com/detail/CVE-2007-5720?lang=en
